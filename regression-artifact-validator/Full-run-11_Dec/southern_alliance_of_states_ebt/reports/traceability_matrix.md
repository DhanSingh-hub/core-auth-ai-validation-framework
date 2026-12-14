# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-df887e6bfd` · Filter `full-atl105` · Selection `{"network": ["SOUTHERN_ALLIANCE_OF_STATES"], "platform": ["BUYPASS"], "program": ["EBT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T15:03:03.776261+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T15:03:05.313697+00:00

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
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020320 |  | PASS | test_data/TD-TC-020320.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020321 |  | PASS | test_data/TD-TC-020321.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020322 |  | PASS | step 1: test_data/TD-TC-020322.step1.balance-inquiry.json; step 2: test_data/TD-TC-020322.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020323 |  | PASS | test_data/TD-TC-020323.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-020328 |  | PASS | test_data/TD-TC-020328.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-020329 |  | PASS | test_data/TD-TC-020329.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-020330 |  | PASS | step 1: test_data/TD-TC-020330.step1.balance-inquiry.json; step 2: test_data/TD-TC-020330.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-020331 |  | PASS | test_data/TD-TC-020331.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-020316 |  | PASS | test_data/TD-TC-020316.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-020317 |  | PASS | test_data/TD-TC-020317.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-020318 |  | PASS | step 1: test_data/TD-TC-020318.step1.balance-inquiry.json; step 2: test_data/TD-TC-020318.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-020324 |  | PASS | test_data/TD-TC-020324.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-020325 |  | PASS | test_data/TD-TC-020325.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-020326 |  | PASS | step 1: test_data/TD-TC-020326.step1.balance-inquiry.json; step 2: test_data/TD-TC-020326.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-020327 |  | PASS | test_data/TD-TC-020327.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020191 |  | PASS | test_data/TD-TC-020191.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020192 |  | PASS | test_data/TD-TC-020192.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020194 |  | PASS | test_data/TD-TC-020194.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020195 |  | PASS | test_data/TD-TC-020195.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020196 |  | PASS | test_data/TD-TC-020196.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020198 |  | PASS | test_data/TD-TC-020198.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020199 |  | PASS | test_data/TD-TC-020199.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020203 |  | PASS | test_data/TD-TC-020203.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020204 |  | PASS | test_data/TD-TC-020204.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020205 |  | PASS | test_data/TD-TC-020205.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020206 |  | PASS | test_data/TD-TC-020206.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020208 |  | PASS | step 1: test_data/TD-TC-020208.step1.purchase.json; step 2: test_data/TD-TC-020208.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020209 |  | PASS | step 1: test_data/TD-TC-020209.step1.purchase.json; step 2: test_data/TD-TC-020209.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020210 |  | PASS | step 1: test_data/TD-TC-020210.step1.purchase.json; step 2: test_data/TD-TC-020210.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020211 |  | PASS | step 1: test_data/TD-TC-020211.step1.purchase.json; step 2: test_data/TD-TC-020211.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020212 |  | PASS | step 1: test_data/TD-TC-020212.step1.purchase.json; step 2: test_data/TD-TC-020212.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020213 |  | PASS | step 1: test_data/TD-TC-020213.step1.purchase.json; step 2: test_data/TD-TC-020213.step2.timeout-reversal.json; step 3: test_data/TD-TC-020213.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020214 |  | PASS | step 1: test_data/TD-TC-020214.step1.purchase.json; step 2: test_data/TD-TC-020214.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020215 |  | PASS | step 1: test_data/TD-TC-020215.step1.purchase.json; step 2: test_data/TD-TC-020215.step2.timeout-reversal.json; step 3: test_data/TD-TC-020215.step3.timeout-reversal.json; step 4: test_data/TD-TC-020215.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020216 |  | PASS | step 1: test_data/TD-TC-020216.step1.purchase.json; step 2: test_data/TD-TC-020216.step2.reversal.json; step 3: test_data/TD-TC-020216.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020217 |  | PASS | step 1: test_data/TD-TC-020217.step1.purchase.json; step 2: test_data/TD-TC-020217.step2.timeout-reversal.json; step 3: test_data/TD-TC-020217.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020218 |  | PASS | step 1: test_data/TD-TC-020218.step1.purchase.json; step 2: test_data/TD-TC-020218.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020220 |  | PASS | test_data/TD-TC-020220.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020221 |  | PASS | test_data/TD-TC-020221.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020223 |  | PASS | test_data/TD-TC-020223.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020258 |  | PASS | test_data/TD-TC-020258.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020259 |  | PASS | test_data/TD-TC-020259.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020261 |  | PASS | test_data/TD-TC-020261.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020262 |  | PASS | test_data/TD-TC-020262.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020263 |  | PASS | test_data/TD-TC-020263.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020265 |  | PASS | test_data/TD-TC-020265.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020266 |  | PASS | test_data/TD-TC-020266.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020270 |  | PASS | test_data/TD-TC-020270.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020271 |  | PASS | test_data/TD-TC-020271.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020272 |  | PASS | test_data/TD-TC-020272.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020273 |  | PASS | test_data/TD-TC-020273.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020275 |  | PASS | test_data/TD-TC-020275.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020276 |  | PASS | step 1: test_data/TD-TC-020276.step1.purchase.json; step 2: test_data/TD-TC-020276.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020277 |  | PASS | step 1: test_data/TD-TC-020277.step1.purchase.json; step 2: test_data/TD-TC-020277.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020278 |  | PASS | step 1: test_data/TD-TC-020278.step1.purchase.json; step 2: test_data/TD-TC-020278.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020279 |  | PASS | step 1: test_data/TD-TC-020279.step1.purchase.json; step 2: test_data/TD-TC-020279.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020280 |  | PASS | step 1: test_data/TD-TC-020280.step1.purchase.json; step 2: test_data/TD-TC-020280.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020281 |  | PASS | step 1: test_data/TD-TC-020281.step1.purchase.json; step 2: test_data/TD-TC-020281.step2.timeout-reversal.json; step 3: test_data/TD-TC-020281.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020282 |  | PASS | step 1: test_data/TD-TC-020282.step1.purchase.json; step 2: test_data/TD-TC-020282.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020283 |  | PASS | step 1: test_data/TD-TC-020283.step1.purchase.json; step 2: test_data/TD-TC-020283.step2.timeout-reversal.json; step 3: test_data/TD-TC-020283.step3.timeout-reversal.json; step 4: test_data/TD-TC-020283.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020284 |  | PASS | step 1: test_data/TD-TC-020284.step1.purchase.json; step 2: test_data/TD-TC-020284.step2.reversal.json; step 3: test_data/TD-TC-020284.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020285 |  | PASS | step 1: test_data/TD-TC-020285.step1.purchase.json; step 2: test_data/TD-TC-020285.step2.timeout-reversal.json; step 3: test_data/TD-TC-020285.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020286 |  | PASS | step 1: test_data/TD-TC-020286.step1.purchase.json; step 2: test_data/TD-TC-020286.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020288 |  | PASS | test_data/TD-TC-020288.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020289 |  | PASS | test_data/TD-TC-020289.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-020291 |  | PASS | test_data/TD-TC-020291.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020150 |  | PASS | test_data/TD-TC-020150.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020151 |  | PASS | test_data/TD-TC-020151.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020153 |  | PASS | test_data/TD-TC-020153.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020154 |  | PASS | test_data/TD-TC-020154.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020155 |  | PASS | test_data/TD-TC-020155.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020157 |  | PASS | test_data/TD-TC-020157.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020158 |  | PASS | test_data/TD-TC-020158.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020162 |  | PASS | test_data/TD-TC-020162.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020163 |  | PASS | test_data/TD-TC-020163.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020164 |  | PASS | test_data/TD-TC-020164.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020165 |  | PASS | test_data/TD-TC-020165.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020166 |  | PASS | test_data/TD-TC-020166.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020168 |  | PASS | test_data/TD-TC-020168.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020169 |  | PASS | test_data/TD-TC-020169.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020170 |  | PASS | step 1: test_data/TD-TC-020170.step1.purchase.json; step 2: test_data/TD-TC-020170.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020171 |  | PASS | step 1: test_data/TD-TC-020171.step1.purchase.json; step 2: test_data/TD-TC-020171.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020172 |  | PASS | step 1: test_data/TD-TC-020172.step1.purchase.json; step 2: test_data/TD-TC-020172.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020173 |  | PASS | step 1: test_data/TD-TC-020173.step1.purchase.json; step 2: test_data/TD-TC-020173.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020174 |  | PASS | step 1: test_data/TD-TC-020174.step1.purchase.json; step 2: test_data/TD-TC-020174.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020175 |  | PASS | step 1: test_data/TD-TC-020175.step1.purchase.json; step 2: test_data/TD-TC-020175.step2.timeout-reversal.json; step 3: test_data/TD-TC-020175.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020176 |  | PASS | step 1: test_data/TD-TC-020176.step1.purchase.json; step 2: test_data/TD-TC-020176.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020177 |  | PASS | step 1: test_data/TD-TC-020177.step1.purchase.json; step 2: test_data/TD-TC-020177.step2.timeout-reversal.json; step 3: test_data/TD-TC-020177.step3.timeout-reversal.json; step 4: test_data/TD-TC-020177.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020178 |  | PASS | step 1: test_data/TD-TC-020178.step1.purchase.json; step 2: test_data/TD-TC-020178.step2.reversal.json; step 3: test_data/TD-TC-020178.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020179 |  | PASS | step 1: test_data/TD-TC-020179.step1.purchase.json; step 2: test_data/TD-TC-020179.step2.timeout-reversal.json; step 3: test_data/TD-TC-020179.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020180 |  | PASS | step 1: test_data/TD-TC-020180.step1.purchase.json; step 2: test_data/TD-TC-020180.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020183 |  | PASS | test_data/TD-TC-020183.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020185 |  | PASS | test_data/TD-TC-020185.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020186 |  | PASS | test_data/TD-TC-020186.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020187 |  | PASS | test_data/TD-TC-020187.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020188 |  | PASS | test_data/TD-TC-020188.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020189 |  | PASS | test_data/TD-TC-020189.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE | business_scenario | request | TC-020190 |  | PASS | test_data/TD-TC-020190.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020224 |  | PASS | test_data/TD-TC-020224.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020225 |  | PASS | test_data/TD-TC-020225.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020227 |  | PASS | test_data/TD-TC-020227.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020228 |  | PASS | test_data/TD-TC-020228.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020229 |  | PASS | test_data/TD-TC-020229.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020231 |  | PASS | test_data/TD-TC-020231.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020232 |  | PASS | test_data/TD-TC-020232.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020236 |  | PASS | test_data/TD-TC-020236.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020237 |  | PASS | test_data/TD-TC-020237.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020238 |  | PASS | test_data/TD-TC-020238.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020239 |  | PASS | test_data/TD-TC-020239.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020241 |  | PASS | test_data/TD-TC-020241.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020242 |  | PASS | step 1: test_data/TD-TC-020242.step1.purchase.json; step 2: test_data/TD-TC-020242.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020243 |  | PASS | step 1: test_data/TD-TC-020243.step1.purchase.json; step 2: test_data/TD-TC-020243.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020244 |  | PASS | step 1: test_data/TD-TC-020244.step1.purchase.json; step 2: test_data/TD-TC-020244.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020245 |  | PASS | step 1: test_data/TD-TC-020245.step1.purchase.json; step 2: test_data/TD-TC-020245.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020246 |  | PASS | step 1: test_data/TD-TC-020246.step1.purchase.json; step 2: test_data/TD-TC-020246.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020247 |  | PASS | step 1: test_data/TD-TC-020247.step1.purchase.json; step 2: test_data/TD-TC-020247.step2.timeout-reversal.json; step 3: test_data/TD-TC-020247.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020248 |  | PASS | step 1: test_data/TD-TC-020248.step1.purchase.json; step 2: test_data/TD-TC-020248.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020249 |  | PASS | step 1: test_data/TD-TC-020249.step1.purchase.json; step 2: test_data/TD-TC-020249.step2.timeout-reversal.json; step 3: test_data/TD-TC-020249.step3.timeout-reversal.json; step 4: test_data/TD-TC-020249.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020250 |  | PASS | step 1: test_data/TD-TC-020250.step1.purchase.json; step 2: test_data/TD-TC-020250.step2.reversal.json; step 3: test_data/TD-TC-020250.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020251 |  | PASS | step 1: test_data/TD-TC-020251.step1.purchase.json; step 2: test_data/TD-TC-020251.step2.timeout-reversal.json; step 3: test_data/TD-TC-020251.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020252 |  | PASS | step 1: test_data/TD-TC-020252.step1.purchase.json; step 2: test_data/TD-TC-020252.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020254 |  | PASS | test_data/TD-TC-020254.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020255 |  | PASS | test_data/TD-TC-020255.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL | business_scenario | request | TC-020257 |  | PASS | test_data/TD-TC-020257.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020298 |  | PASS | test_data/TD-TC-020298.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020299 |  | PASS | test_data/TD-TC-020299.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020300 |  | PASS | step 1: test_data/TD-TC-020300.step1.return.json; step 2: test_data/TD-TC-020300.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020301 |  | PASS | step 1: test_data/TD-TC-020301.step1.return.json; step 2: test_data/TD-TC-020301.step2.void-return.json; step 3: test_data/TD-TC-020301.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020302 |  | PASS | step 1: test_data/TD-TC-020302.step1.return.json; step 2: test_data/TD-TC-020302.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-020303 |  | PASS | test_data/TD-TC-020303.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-020310 |  | PASS | test_data/TD-TC-020310.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-020311 |  | PASS | test_data/TD-TC-020311.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-020312 |  | PASS | step 1: test_data/TD-TC-020312.step1.return.json; step 2: test_data/TD-TC-020312.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-020313 |  | PASS | step 1: test_data/TD-TC-020313.step1.return.json; step 2: test_data/TD-TC-020313.step2.void-return.json; step 3: test_data/TD-TC-020313.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-020314 |  | PASS | step 1: test_data/TD-TC-020314.step1.return.json; step 2: test_data/TD-TC-020314.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-020315 |  | PASS | test_data/TD-TC-020315.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-020332 |  | PASS | test_data/TD-TC-020332.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MAGSTRIPE | business_scenario | request | TC-020292 |  | PASS | test_data/TD-TC-020292.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MAGSTRIPE | business_scenario | request | TC-020293 |  | PASS | test_data/TD-TC-020293.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MAGSTRIPE | business_scenario | request | TC-020294 |  | PASS | step 1: test_data/TD-TC-020294.step1.return.json; step 2: test_data/TD-TC-020294.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MAGSTRIPE | business_scenario | request | TC-020295 |  | PASS | step 1: test_data/TD-TC-020295.step1.return.json; step 2: test_data/TD-TC-020295.step2.void-return.json; step 3: test_data/TD-TC-020295.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MAGSTRIPE | business_scenario | request | TC-020296 |  | PASS | step 1: test_data/TD-TC-020296.step1.return.json; step 2: test_data/TD-TC-020296.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MANUAL | business_scenario | request | TC-020304 |  | PASS | test_data/TD-TC-020304.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MANUAL | business_scenario | request | TC-020305 |  | PASS | test_data/TD-TC-020305.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MANUAL | business_scenario | request | TC-020306 |  | PASS | step 1: test_data/TD-TC-020306.step1.return.json; step 2: test_data/TD-TC-020306.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MANUAL | business_scenario | request | TC-020307 |  | PASS | step 1: test_data/TD-TC-020307.step1.return.json; step 2: test_data/TD-TC-020307.step2.void-return.json; step 3: test_data/TD-TC-020307.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MANUAL | business_scenario | request | TC-020308 |  | PASS | step 1: test_data/TD-TC-020308.step1.return.json; step 2: test_data/TD-TC-020308.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MANUAL | business_scenario | request | TC-020309 |  | PASS | test_data/TD-TC-020309.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CF8F27F7 | BUYPASS ATL105 Southern Alliance of States EBT | TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-CF8F27F7 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Southern Alliance of States EBT
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020320** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Contactless Magnetic Stripe — TC-020320 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020320.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-020321** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Contactless Magnetic Stripe — TC-020321 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020321.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-020322** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Contactless Magnetic Stripe — TC-020322 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020322.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-020322.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020322.step2.totals.json`
  - **TC-020323** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Contactless Magnetic Stripe — TC-020323 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020323.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020328** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-020328 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020328.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-020329** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-020329 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020329.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-020330** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-020330 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020330.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-020330.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020330.step2.totals.json`
  - **TC-020331** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-020331 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020331.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020316** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Magnetic Stripe — TC-020316 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020316.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-020317** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Magnetic Stripe — TC-020317 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020317.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-020318** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Magnetic Stripe — TC-020318 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020318.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-020318.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020318.step2.totals.json`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MANUAL** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020324** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Manual / Keyed — TC-020324 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020324.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-020325** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Manual / Keyed — TC-020325 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020325.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-020326** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Manual / Keyed — TC-020326 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020326.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-020326.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020326.step2.totals.json`
  - **TC-020327** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Manual / Keyed — TC-020327 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020327.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MANUAL@MCC_6051** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MANUAL@MCC_6211** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020191** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020191 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020191.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020192** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020192 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020192.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020194** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020194 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020194.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020195** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020195 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020195.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020196** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020196 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020196.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020198** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020198 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020198.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020199** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020199 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020199.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020203** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020203 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020203.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020204** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020204 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020204.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020205** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020205 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020205.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020206** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020206 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020206.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020208** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020208 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020208.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020208.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-020208.step2.reversal.json`
  - **TC-020209** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020209 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020209.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020209.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020209.step2.timeout-reversal.json`
  - **TC-020210** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020210 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020210.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020210.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-020210.step2.void.json`
  - **TC-020211** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020211 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020211.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020211.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020211.step2.timeout-reversal.json`
  - **TC-020212** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020212 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020212.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020212.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-020212.step2.split-tender.json`
  - **TC-020213** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020213 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020213.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020213.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020213.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-020213.step3.purchase.json`
  - **TC-020214** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020214 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020214.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020214.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020214.step2.timeout-reversal.json`
  - **TC-020215** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020215 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020215.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020215.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020215.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020215.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020215.step4.timeout-reversal.json`
  - **TC-020216** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020216 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020216.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020216.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-020216.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020216.step3.totals.json`
  - **TC-020217** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020217 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020217.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020217.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020217.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020217.step3.totals.json`
  - **TC-020218** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020218 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020218.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020218.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020218.step2.totals.json`
  - **TC-020220** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020220 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020220.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020221** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020221 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020221.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020223** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe — TC-020223 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020223.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020258** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020258 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020258.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020259** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020259 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020259.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020261** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020261 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020261.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020262** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020262 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020262.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020263** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020263 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020263.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020265** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020265 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020265.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020266** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020266 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020266.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020270** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020270 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020270.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020271** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020271 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020271.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020272** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020272 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020272.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020273** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020273 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020273.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020275** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020275 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020275.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020276** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020276 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020276.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020276.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-020276.step2.reversal.json`
  - **TC-020277** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020277 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020277.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020277.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020277.step2.timeout-reversal.json`
  - **TC-020278** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020278 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020278.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020278.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-020278.step2.void.json`
  - **TC-020279** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020279 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020279.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020279.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020279.step2.timeout-reversal.json`
  - **TC-020280** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020280 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020280.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020280.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-020280.step2.split-tender.json`
  - **TC-020281** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020281 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020281.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020281.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020281.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-020281.step3.purchase.json`
  - **TC-020282** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020282 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020282.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020282.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020282.step2.timeout-reversal.json`
  - **TC-020283** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020283 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020283.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020283.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020283.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020283.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020283.step4.timeout-reversal.json`
  - **TC-020284** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020284 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020284.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020284.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-020284.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020284.step3.totals.json`
  - **TC-020285** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020285 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020285.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020285.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020285.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020285.step3.totals.json`
  - **TC-020286** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020286 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020286.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020286.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020286.step2.totals.json`
  - **TC-020288** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020288 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020288.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020289** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020289 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020289.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020291** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-020291 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020291.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020150** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020150 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020150.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020151** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020151 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020151.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020153** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020153 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020153.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020154** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020154 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020154.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020155** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020155 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020155.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020157** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020157 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020157.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020158** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020158 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020158.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020162** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020162 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020162.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020163** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020163 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020163.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020164** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020164 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020164.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020165** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020165 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020165.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020166** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020166 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020166.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020168** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020168 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020168.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020169** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020169 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020169.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020170** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020170 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020170.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020170.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-020170.step2.reversal.json`
  - **TC-020171** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020171 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020171.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020171.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020171.step2.timeout-reversal.json`
  - **TC-020172** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020172 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020172.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020172.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-020172.step2.void.json`
  - **TC-020173** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020173 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020173.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020173.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020173.step2.timeout-reversal.json`
  - **TC-020174** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020174 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020174.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020174.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-020174.step2.split-tender.json`
  - **TC-020175** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020175 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020175.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020175.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020175.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-020175.step3.purchase.json`
  - **TC-020176** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020176 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020176.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020176.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020176.step2.timeout-reversal.json`
  - **TC-020177** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020177 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020177.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020177.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020177.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020177.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020177.step4.timeout-reversal.json`
  - **TC-020178** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020178 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020178.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020178.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-020178.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020178.step3.totals.json`
  - **TC-020179** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020179 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020179.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020179.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020179.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020179.step3.totals.json`
  - **TC-020180** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020180 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020180.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020180.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020180.step2.totals.json`
  - **TC-020183** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020183 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020183.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020185** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020185 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020185.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020186** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020186 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020186.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020187** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020187 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020187.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020188** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020188 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020188.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020189** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020189 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020189.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020190** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe — TC-020190 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020190.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020224** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020224 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020224.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020225** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020225 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020225.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020227** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020227 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020227.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020228** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020228 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020228.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020229** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020229 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020229.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020231** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020231 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020231.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020232** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020232 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020232.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020236** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020236 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020236.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020237** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020237 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020237.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020238** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020238 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020238.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020239** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020239 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020239.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020241** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020241 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020241.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020242** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020242 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020242.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020242.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-020242.step2.reversal.json`
  - **TC-020243** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020243 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020243.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020243.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020243.step2.timeout-reversal.json`
  - **TC-020244** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020244 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020244.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020244.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-020244.step2.void.json`
  - **TC-020245** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020245 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020245.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020245.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020245.step2.timeout-reversal.json`
  - **TC-020246** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020246 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020246.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020246.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-020246.step2.split-tender.json`
  - **TC-020247** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020247 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020247.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020247.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020247.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-020247.step3.purchase.json`
  - **TC-020248** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020248 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020248.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020248.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020248.step2.timeout-reversal.json`
  - **TC-020249** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020249 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020249.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020249.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020249.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020249.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020249.step4.timeout-reversal.json`
  - **TC-020250** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020250 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020250.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020250.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-020250.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020250.step3.totals.json`
  - **TC-020251** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020251 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020251.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020251.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-020251.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020251.step3.totals.json`
  - **TC-020252** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020252 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020252.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-020252.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020252.step2.totals.json`
  - **TC-020254** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020254 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020254.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020255** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020255 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020255.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020257** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed — TC-020257 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020257.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020298** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Magnetic Stripe — TC-020298 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020298.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020299** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Magnetic Stripe — TC-020299 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020299.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020300** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Magnetic Stripe — TC-020300 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020300.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020300.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-020300.step2.void-return.json`
  - **TC-020301** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Magnetic Stripe — TC-020301 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020301.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020301.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-020301.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020301.step3.totals.json`
  - **TC-020302** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Magnetic Stripe — TC-020302 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020302.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020302.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020302.step2.totals.json`
  - **TC-020303** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Magnetic Stripe — TC-020303 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020303.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020310** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Mobile Commerce Device — TC-020310 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020310.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020311** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Mobile Commerce Device — TC-020311 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020311.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020312** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Mobile Commerce Device — TC-020312 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020312.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020312.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-020312.step2.void-return.json`
  - **TC-020313** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Mobile Commerce Device — TC-020313 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020313.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020313.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-020313.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020313.step3.totals.json`
  - **TC-020314** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Mobile Commerce Device — TC-020314 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020314.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020314.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020314.step2.totals.json`
  - **TC-020315** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Mobile Commerce Device — TC-020315 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020315.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020332** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Mobile Commerce Device — TC-020332 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020332.json` — 3 segments, 20 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 000000000` (deliberate_violation, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 132` (spec_derived, pNone)
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MAGSTRIPE** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020292** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Magnetic Stripe — TC-020292 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020292.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020293** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Magnetic Stripe — TC-020293 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020293.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-020294** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Magnetic Stripe — TC-020294 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020294.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020294.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-020294.step2.void-return.json`
  - **TC-020295** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Magnetic Stripe — TC-020295 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020295.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020295.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-020295.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020295.step3.totals.json`
  - **TC-020296** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Magnetic Stripe — TC-020296 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020296.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020296.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020296.step2.totals.json`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MANUAL** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-020304** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Manual / Keyed — TC-020304 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020304.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020305** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Manual / Keyed — TC-020305 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020305.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-020306** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Manual / Keyed — TC-020306 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020306.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020306.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-020306.step2.void-return.json`
  - **TC-020307** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Manual / Keyed — TC-020307 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020307.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020307.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-020307.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-020307.step3.totals.json`
  - **TC-020308** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Manual / Keyed — TC-020308 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020308.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-020308.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-020308.step2.totals.json`
  - **TC-020309** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Manual / Keyed — TC-020309 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-020309.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-SOUTHERN_ALLIANCE_OF_STATES-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Southern Alliance of States EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
