# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-fe519e3f21` · Filter `full-atl105` · Selection `{"network": ["DELUXE"], "platform": ["BUYPASS"], "program": ["EBT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T14:51:39.719115+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T14:51:41.131262+00:00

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
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019100 |  | PASS | test_data/TD-TC-019100.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019101 |  | PASS | test_data/TD-TC-019101.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019102 |  | PASS | step 1: test_data/TD-TC-019102.step1.balance-inquiry.json; step 2: test_data/TD-TC-019102.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019103 |  | PASS | test_data/TD-TC-019103.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-019108 |  | PASS | test_data/TD-TC-019108.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-019109 |  | PASS | test_data/TD-TC-019109.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-019110 |  | PASS | step 1: test_data/TD-TC-019110.step1.balance-inquiry.json; step 2: test_data/TD-TC-019110.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-019111 |  | PASS | test_data/TD-TC-019111.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-019096 |  | PASS | test_data/TD-TC-019096.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-019097 |  | PASS | test_data/TD-TC-019097.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-019098 |  | PASS | step 1: test_data/TD-TC-019098.step1.balance-inquiry.json; step 2: test_data/TD-TC-019098.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-019104 |  | PASS | test_data/TD-TC-019104.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-019105 |  | PASS | test_data/TD-TC-019105.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-019106 |  | PASS | step 1: test_data/TD-TC-019106.step1.balance-inquiry.json; step 2: test_data/TD-TC-019106.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-019107 |  | PASS | test_data/TD-TC-019107.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018971 |  | PASS | test_data/TD-TC-018971.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018972 |  | PASS | test_data/TD-TC-018972.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018974 |  | PASS | test_data/TD-TC-018974.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018975 |  | PASS | test_data/TD-TC-018975.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018976 |  | PASS | test_data/TD-TC-018976.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018978 |  | PASS | test_data/TD-TC-018978.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018979 |  | PASS | test_data/TD-TC-018979.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018983 |  | PASS | test_data/TD-TC-018983.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018984 |  | PASS | test_data/TD-TC-018984.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018985 |  | PASS | test_data/TD-TC-018985.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018986 |  | PASS | test_data/TD-TC-018986.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018988 |  | PASS | step 1: test_data/TD-TC-018988.step1.purchase.json; step 2: test_data/TD-TC-018988.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018989 |  | PASS | step 1: test_data/TD-TC-018989.step1.purchase.json; step 2: test_data/TD-TC-018989.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018990 |  | PASS | step 1: test_data/TD-TC-018990.step1.purchase.json; step 2: test_data/TD-TC-018990.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018991 |  | PASS | step 1: test_data/TD-TC-018991.step1.purchase.json; step 2: test_data/TD-TC-018991.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018992 |  | PASS | step 1: test_data/TD-TC-018992.step1.purchase.json; step 2: test_data/TD-TC-018992.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018993 |  | PASS | step 1: test_data/TD-TC-018993.step1.purchase.json; step 2: test_data/TD-TC-018993.step2.timeout-reversal.json; step 3: test_data/TD-TC-018993.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018994 |  | PASS | step 1: test_data/TD-TC-018994.step1.purchase.json; step 2: test_data/TD-TC-018994.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018995 |  | PASS | step 1: test_data/TD-TC-018995.step1.purchase.json; step 2: test_data/TD-TC-018995.step2.timeout-reversal.json; step 3: test_data/TD-TC-018995.step3.timeout-reversal.json; step 4: test_data/TD-TC-018995.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018996 |  | PASS | step 1: test_data/TD-TC-018996.step1.purchase.json; step 2: test_data/TD-TC-018996.step2.reversal.json; step 3: test_data/TD-TC-018996.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018997 |  | PASS | step 1: test_data/TD-TC-018997.step1.purchase.json; step 2: test_data/TD-TC-018997.step2.timeout-reversal.json; step 3: test_data/TD-TC-018997.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018998 |  | PASS | step 1: test_data/TD-TC-018998.step1.purchase.json; step 2: test_data/TD-TC-018998.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019000 |  | PASS | test_data/TD-TC-019000.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019001 |  | PASS | test_data/TD-TC-019001.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019003 |  | PASS | test_data/TD-TC-019003.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019038 |  | PASS | test_data/TD-TC-019038.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019039 |  | PASS | test_data/TD-TC-019039.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019041 |  | PASS | test_data/TD-TC-019041.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019042 |  | PASS | test_data/TD-TC-019042.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019043 |  | PASS | test_data/TD-TC-019043.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019045 |  | PASS | test_data/TD-TC-019045.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019046 |  | PASS | test_data/TD-TC-019046.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019050 |  | PASS | test_data/TD-TC-019050.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019051 |  | PASS | test_data/TD-TC-019051.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019052 |  | PASS | test_data/TD-TC-019052.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019053 |  | PASS | test_data/TD-TC-019053.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019055 |  | PASS | test_data/TD-TC-019055.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019056 |  | PASS | step 1: test_data/TD-TC-019056.step1.purchase.json; step 2: test_data/TD-TC-019056.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019057 |  | PASS | step 1: test_data/TD-TC-019057.step1.purchase.json; step 2: test_data/TD-TC-019057.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019058 |  | PASS | step 1: test_data/TD-TC-019058.step1.purchase.json; step 2: test_data/TD-TC-019058.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019059 |  | PASS | step 1: test_data/TD-TC-019059.step1.purchase.json; step 2: test_data/TD-TC-019059.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019060 |  | PASS | step 1: test_data/TD-TC-019060.step1.purchase.json; step 2: test_data/TD-TC-019060.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019061 |  | PASS | step 1: test_data/TD-TC-019061.step1.purchase.json; step 2: test_data/TD-TC-019061.step2.timeout-reversal.json; step 3: test_data/TD-TC-019061.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019062 |  | PASS | step 1: test_data/TD-TC-019062.step1.purchase.json; step 2: test_data/TD-TC-019062.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019063 |  | PASS | step 1: test_data/TD-TC-019063.step1.purchase.json; step 2: test_data/TD-TC-019063.step2.timeout-reversal.json; step 3: test_data/TD-TC-019063.step3.timeout-reversal.json; step 4: test_data/TD-TC-019063.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019064 |  | PASS | step 1: test_data/TD-TC-019064.step1.purchase.json; step 2: test_data/TD-TC-019064.step2.reversal.json; step 3: test_data/TD-TC-019064.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019065 |  | PASS | step 1: test_data/TD-TC-019065.step1.purchase.json; step 2: test_data/TD-TC-019065.step2.timeout-reversal.json; step 3: test_data/TD-TC-019065.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019066 |  | PASS | step 1: test_data/TD-TC-019066.step1.purchase.json; step 2: test_data/TD-TC-019066.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019068 |  | PASS | test_data/TD-TC-019068.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019069 |  | PASS | test_data/TD-TC-019069.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019071 |  | PASS | test_data/TD-TC-019071.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018930 |  | PASS | test_data/TD-TC-018930.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018931 |  | PASS | test_data/TD-TC-018931.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018933 |  | PASS | test_data/TD-TC-018933.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018934 |  | PASS | test_data/TD-TC-018934.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018935 |  | PASS | test_data/TD-TC-018935.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018937 |  | PASS | test_data/TD-TC-018937.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018938 |  | PASS | test_data/TD-TC-018938.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018942 |  | PASS | test_data/TD-TC-018942.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018943 |  | PASS | test_data/TD-TC-018943.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018944 |  | PASS | test_data/TD-TC-018944.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018945 |  | PASS | test_data/TD-TC-018945.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018946 |  | PASS | test_data/TD-TC-018946.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018948 |  | PASS | test_data/TD-TC-018948.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018949 |  | PASS | test_data/TD-TC-018949.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018950 |  | PASS | step 1: test_data/TD-TC-018950.step1.purchase.json; step 2: test_data/TD-TC-018950.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018951 |  | PASS | step 1: test_data/TD-TC-018951.step1.purchase.json; step 2: test_data/TD-TC-018951.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018952 |  | PASS | step 1: test_data/TD-TC-018952.step1.purchase.json; step 2: test_data/TD-TC-018952.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018953 |  | PASS | step 1: test_data/TD-TC-018953.step1.purchase.json; step 2: test_data/TD-TC-018953.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018954 |  | PASS | step 1: test_data/TD-TC-018954.step1.purchase.json; step 2: test_data/TD-TC-018954.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018955 |  | PASS | step 1: test_data/TD-TC-018955.step1.purchase.json; step 2: test_data/TD-TC-018955.step2.timeout-reversal.json; step 3: test_data/TD-TC-018955.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018956 |  | PASS | step 1: test_data/TD-TC-018956.step1.purchase.json; step 2: test_data/TD-TC-018956.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018957 |  | PASS | step 1: test_data/TD-TC-018957.step1.purchase.json; step 2: test_data/TD-TC-018957.step2.timeout-reversal.json; step 3: test_data/TD-TC-018957.step3.timeout-reversal.json; step 4: test_data/TD-TC-018957.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018958 |  | PASS | step 1: test_data/TD-TC-018958.step1.purchase.json; step 2: test_data/TD-TC-018958.step2.reversal.json; step 3: test_data/TD-TC-018958.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018959 |  | PASS | step 1: test_data/TD-TC-018959.step1.purchase.json; step 2: test_data/TD-TC-018959.step2.timeout-reversal.json; step 3: test_data/TD-TC-018959.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018960 |  | PASS | step 1: test_data/TD-TC-018960.step1.purchase.json; step 2: test_data/TD-TC-018960.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018963 |  | PASS | test_data/TD-TC-018963.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018965 |  | PASS | test_data/TD-TC-018965.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018966 |  | PASS | test_data/TD-TC-018966.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018967 |  | PASS | test_data/TD-TC-018967.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018968 |  | PASS | test_data/TD-TC-018968.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018969 |  | PASS | test_data/TD-TC-018969.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018970 |  | PASS | test_data/TD-TC-018970.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019004 |  | PASS | test_data/TD-TC-019004.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019005 |  | PASS | test_data/TD-TC-019005.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019007 |  | PASS | test_data/TD-TC-019007.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019008 |  | PASS | test_data/TD-TC-019008.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019009 |  | PASS | test_data/TD-TC-019009.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019011 |  | PASS | test_data/TD-TC-019011.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019012 |  | PASS | test_data/TD-TC-019012.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019016 |  | PASS | test_data/TD-TC-019016.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019017 |  | PASS | test_data/TD-TC-019017.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019018 |  | PASS | test_data/TD-TC-019018.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019019 |  | PASS | test_data/TD-TC-019019.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019021 |  | PASS | test_data/TD-TC-019021.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019022 |  | PASS | step 1: test_data/TD-TC-019022.step1.purchase.json; step 2: test_data/TD-TC-019022.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019023 |  | PASS | step 1: test_data/TD-TC-019023.step1.purchase.json; step 2: test_data/TD-TC-019023.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019024 |  | PASS | step 1: test_data/TD-TC-019024.step1.purchase.json; step 2: test_data/TD-TC-019024.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019025 |  | PASS | step 1: test_data/TD-TC-019025.step1.purchase.json; step 2: test_data/TD-TC-019025.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019026 |  | PASS | step 1: test_data/TD-TC-019026.step1.purchase.json; step 2: test_data/TD-TC-019026.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019027 |  | PASS | step 1: test_data/TD-TC-019027.step1.purchase.json; step 2: test_data/TD-TC-019027.step2.timeout-reversal.json; step 3: test_data/TD-TC-019027.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019028 |  | PASS | step 1: test_data/TD-TC-019028.step1.purchase.json; step 2: test_data/TD-TC-019028.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019029 |  | PASS | step 1: test_data/TD-TC-019029.step1.purchase.json; step 2: test_data/TD-TC-019029.step2.timeout-reversal.json; step 3: test_data/TD-TC-019029.step3.timeout-reversal.json; step 4: test_data/TD-TC-019029.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019030 |  | PASS | step 1: test_data/TD-TC-019030.step1.purchase.json; step 2: test_data/TD-TC-019030.step2.reversal.json; step 3: test_data/TD-TC-019030.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019031 |  | PASS | step 1: test_data/TD-TC-019031.step1.purchase.json; step 2: test_data/TD-TC-019031.step2.timeout-reversal.json; step 3: test_data/TD-TC-019031.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019032 |  | PASS | step 1: test_data/TD-TC-019032.step1.purchase.json; step 2: test_data/TD-TC-019032.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019034 |  | PASS | test_data/TD-TC-019034.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019035 |  | PASS | test_data/TD-TC-019035.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL | business_scenario | request | TC-019037 |  | PASS | test_data/TD-TC-019037.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019078 |  | PASS | test_data/TD-TC-019078.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019079 |  | PASS | test_data/TD-TC-019079.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019080 |  | PASS | step 1: test_data/TD-TC-019080.step1.return.json; step 2: test_data/TD-TC-019080.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019081 |  | PASS | step 1: test_data/TD-TC-019081.step1.return.json; step 2: test_data/TD-TC-019081.step2.void-return.json; step 3: test_data/TD-TC-019081.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019082 |  | PASS | step 1: test_data/TD-TC-019082.step1.return.json; step 2: test_data/TD-TC-019082.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019083 |  | PASS | test_data/TD-TC-019083.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019090 |  | PASS | test_data/TD-TC-019090.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019091 |  | PASS | test_data/TD-TC-019091.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019092 |  | PASS | step 1: test_data/TD-TC-019092.step1.return.json; step 2: test_data/TD-TC-019092.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019093 |  | PASS | step 1: test_data/TD-TC-019093.step1.return.json; step 2: test_data/TD-TC-019093.step2.void-return.json; step 3: test_data/TD-TC-019093.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019094 |  | PASS | step 1: test_data/TD-TC-019094.step1.return.json; step 2: test_data/TD-TC-019094.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019095 |  | PASS | test_data/TD-TC-019095.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019112 |  | PASS | test_data/TD-TC-019112.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-MAGSTRIPE | business_scenario | request | TC-019072 |  | PASS | test_data/TD-TC-019072.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-MAGSTRIPE | business_scenario | request | TC-019073 |  | PASS | test_data/TD-TC-019073.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-MAGSTRIPE | business_scenario | request | TC-019074 |  | PASS | step 1: test_data/TD-TC-019074.step1.return.json; step 2: test_data/TD-TC-019074.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-MAGSTRIPE | business_scenario | request | TC-019075 |  | PASS | step 1: test_data/TD-TC-019075.step1.return.json; step 2: test_data/TD-TC-019075.step2.void-return.json; step 3: test_data/TD-TC-019075.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-MAGSTRIPE | business_scenario | request | TC-019076 |  | PASS | step 1: test_data/TD-TC-019076.step1.return.json; step 2: test_data/TD-TC-019076.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-MANUAL | business_scenario | request | TC-019084 |  | PASS | test_data/TD-TC-019084.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-MANUAL | business_scenario | request | TC-019085 |  | PASS | test_data/TD-TC-019085.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-MANUAL | business_scenario | request | TC-019086 |  | PASS | step 1: test_data/TD-TC-019086.step1.return.json; step 2: test_data/TD-TC-019086.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-MANUAL | business_scenario | request | TC-019087 |  | PASS | step 1: test_data/TD-TC-019087.step1.return.json; step 2: test_data/TD-TC-019087.step2.void-return.json; step 3: test_data/TD-TC-019087.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-MANUAL | business_scenario | request | TC-019088 |  | PASS | step 1: test_data/TD-TC-019088.step1.return.json; step 2: test_data/TD-TC-019088.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-MANUAL | business_scenario | request | TC-019089 |  | PASS | test_data/TD-TC-019089.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-E684DD5B | BUYPASS ATL105 Deluxe EBT | TS-ATL105-EBT-DELUXE-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-E684DD5B — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Deluxe EBT
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019100** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe — TC-019100 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019100.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019101** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe — TC-019101 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019101.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019102** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe — TC-019102 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019102.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-019102.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019102.step2.totals.json`
  - **TC-019103** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe — TC-019103 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019103.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019108** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-019108 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019108.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019109** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-019109 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019109.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019110** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-019110 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019110.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-019110.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019110.step2.totals.json`
  - **TC-019111** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-019111 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019111.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019096** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Magnetic Stripe — TC-019096 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019096.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019097** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Magnetic Stripe — TC-019097 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019097.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019098** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Magnetic Stripe — TC-019098 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019098.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-019098.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019098.step2.totals.json`
- **TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MANUAL** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019104** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Manual / Keyed — TC-019104 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019104.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019105** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Manual / Keyed — TC-019105 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019105.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019106** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Manual / Keyed — TC-019106 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019106.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-019106.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019106.step2.totals.json`
  - **TC-019107** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Manual / Keyed — TC-019107 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019107.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MANUAL@MCC_6051** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MANUAL@MCC_6211** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Deluxe EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018971** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-018971 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018971.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018972** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-018972 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018972.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018974** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-018974 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018974.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018975** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-018975 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018975.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018976** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-018976 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018976.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018978** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-018978 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018978.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018979** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-018979 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018979.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018983** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-018983 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018983.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018984** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-018984 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018984.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018985** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-018985 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018985.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018986** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-018986 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018986.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018988** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-018988 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018988.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018988.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018988.step2.reversal.json`
  - **TC-018989** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-018989 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018989.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018989.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018989.step2.timeout-reversal.json`
  - **TC-018990** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-018990 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018990.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018990.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-018990.step2.void.json`
  - **TC-018991** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-018991 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018991.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018991.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018991.step2.timeout-reversal.json`
  - **TC-018992** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-018992 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018992.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018992.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-018992.step2.split-tender.json`
  - **TC-018993** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-018993 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018993.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018993.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018993.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-018993.step3.purchase.json`
  - **TC-018994** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-018994 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018994.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018994.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018994.step2.timeout-reversal.json`
  - **TC-018995** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-018995 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018995.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018995.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018995.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018995.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018995.step4.timeout-reversal.json`
  - **TC-018996** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-018996 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018996.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018996.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018996.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018996.step3.totals.json`
  - **TC-018997** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-018997 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018997.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018997.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018997.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018997.step3.totals.json`
  - **TC-018998** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-018998 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018998.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018998.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018998.step2.totals.json`
  - **TC-019000** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019000 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019000.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019001** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019001 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019001.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019003** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019003 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019003.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019038** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019038 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019038.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019039** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019039 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019039.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019041** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019041 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019041.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019042** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019042 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019042.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019043** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019043 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019043.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019045** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019045 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019045.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019046** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019046 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019046.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019050** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019050 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019050.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019051** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019051 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019051.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019052** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019052 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019052.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019053** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019053 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019053.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019055** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019055 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019055.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019056** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019056 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019056.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019056.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019056.step2.reversal.json`
  - **TC-019057** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019057 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019057.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019057.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019057.step2.timeout-reversal.json`
  - **TC-019058** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019058 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019058.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019058.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-019058.step2.void.json`
  - **TC-019059** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019059 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019059.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019059.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019059.step2.timeout-reversal.json`
  - **TC-019060** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019060 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019060.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019060.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-019060.step2.split-tender.json`
  - **TC-019061** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019061 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019061.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019061.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019061.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-019061.step3.purchase.json`
  - **TC-019062** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019062 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019062.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019062.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019062.step2.timeout-reversal.json`
  - **TC-019063** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019063 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019063.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019063.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019063.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019063.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019063.step4.timeout-reversal.json`
  - **TC-019064** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019064 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019064.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019064.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019064.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019064.step3.totals.json`
  - **TC-019065** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019065 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019065.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019065.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019065.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019065.step3.totals.json`
  - **TC-019066** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019066 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019066.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019066.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019066.step2.totals.json`
  - **TC-019068** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019068 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019068.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019069** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019069 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019069.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019071** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019071 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019071.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018930** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018930 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018930.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018931** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018931 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018931.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018933** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018933 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018933.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018934** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018934 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018934.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018935** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018935 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018935.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018937** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018937 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018937.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018938** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018938 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018938.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018942** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018942 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018942.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018943** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018943 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018943.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018944** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018944 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018944.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018945** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018945 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018945.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018946** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018946 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018946.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018948** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018948 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018948.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018949** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018949 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018949.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018950** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018950 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018950.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018950.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018950.step2.reversal.json`
  - **TC-018951** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018951 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018951.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018951.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018951.step2.timeout-reversal.json`
  - **TC-018952** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018952 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018952.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018952.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-018952.step2.void.json`
  - **TC-018953** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018953 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018953.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018953.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018953.step2.timeout-reversal.json`
  - **TC-018954** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018954 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018954.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018954.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-018954.step2.split-tender.json`
  - **TC-018955** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018955 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018955.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018955.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018955.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-018955.step3.purchase.json`
  - **TC-018956** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018956 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018956.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018956.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018956.step2.timeout-reversal.json`
  - **TC-018957** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018957 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018957.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018957.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018957.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018957.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018957.step4.timeout-reversal.json`
  - **TC-018958** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018958 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018958.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018958.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018958.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018958.step3.totals.json`
  - **TC-018959** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018959 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018959.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018959.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-018959.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018959.step3.totals.json`
  - **TC-018960** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018960 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018960.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018960.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018960.step2.totals.json`
  - **TC-018963** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018963 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018963.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018965** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018965 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018965.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018966** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018966 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018966.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018967** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018967 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018967.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018968** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018968 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018968.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018969** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018969 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018969.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018970** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe — TC-018970 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018970.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019004** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019004 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019004.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019005** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019005 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019005.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019007** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019007 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019007.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019008** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019008 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019008.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019009** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019009 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019009.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019011** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019011 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019011.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019012** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019012 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019012.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019016** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019016 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019016.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019017** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019017 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019017.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019018** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019018 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019018.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019019** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019019 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019019.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019021** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019021 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019021.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019022** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019022 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019022.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019022.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019022.step2.reversal.json`
  - **TC-019023** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019023 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019023.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019023.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019023.step2.timeout-reversal.json`
  - **TC-019024** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019024 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019024.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019024.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-019024.step2.void.json`
  - **TC-019025** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019025 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019025.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019025.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019025.step2.timeout-reversal.json`
  - **TC-019026** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019026 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019026.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019026.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-019026.step2.split-tender.json`
  - **TC-019027** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019027 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019027.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019027.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019027.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-019027.step3.purchase.json`
  - **TC-019028** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019028 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019028.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019028.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019028.step2.timeout-reversal.json`
  - **TC-019029** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019029 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019029.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019029.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019029.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019029.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019029.step4.timeout-reversal.json`
  - **TC-019030** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019030 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019030.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019030.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019030.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019030.step3.totals.json`
  - **TC-019031** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019031 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019031.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019031.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019031.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019031.step3.totals.json`
  - **TC-019032** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019032 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019032.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019032.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019032.step2.totals.json`
  - **TC-019034** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019034 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019034.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019035** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019035 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019035.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019037** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed — TC-019037 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019037.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Deluxe EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019078** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Magnetic Stripe — TC-019078 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019078.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019079** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Magnetic Stripe — TC-019079 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019079.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019080** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Magnetic Stripe — TC-019080 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019080.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019080.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019080.step2.void-return.json`
  - **TC-019081** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Magnetic Stripe — TC-019081 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019081.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019081.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019081.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019081.step3.totals.json`
  - **TC-019082** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Magnetic Stripe — TC-019082 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019082.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019082.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019082.step2.totals.json`
  - **TC-019083** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Magnetic Stripe — TC-019083 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019083.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019090** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device — TC-019090 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019090.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019091** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device — TC-019091 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019091.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019092** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device — TC-019092 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019092.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019092.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019092.step2.void-return.json`
  - **TC-019093** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device — TC-019093 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019093.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019093.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019093.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019093.step3.totals.json`
  - **TC-019094** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device — TC-019094 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019094.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019094.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019094.step2.totals.json`
  - **TC-019095** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device — TC-019095 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019095.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019112** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device — TC-019112 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019112.json` — 3 segments, 20 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 000000000` (deliberate_violation, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 132` (spec_derived, pNone)
- **TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-RETURN-MAGSTRIPE** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019072** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Magnetic Stripe — TC-019072 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019072.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019073** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Magnetic Stripe — TC-019073 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019073.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019074** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Magnetic Stripe — TC-019074 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019074.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019074.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019074.step2.void-return.json`
  - **TC-019075** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Magnetic Stripe — TC-019075 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019075.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019075.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019075.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019075.step3.totals.json`
  - **TC-019076** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Magnetic Stripe — TC-019076 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019076.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019076.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019076.step2.totals.json`
- **TS-ATL105-EBT-DELUXE-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-RETURN-MANUAL** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019084** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Manual / Keyed — TC-019084 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019084.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019085** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Manual / Keyed — TC-019085 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019085.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019086** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Manual / Keyed — TC-019086 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019086.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019086.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019086.step2.void-return.json`
  - **TC-019087** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Manual / Keyed — TC-019087 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019087.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019087.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019087.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019087.step3.totals.json`
  - **TC-019088** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Manual / Keyed — TC-019088 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019088.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019088.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019088.step2.totals.json`
  - **TC-019089** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Manual / Keyed — TC-019089 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019089.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-DELUXE-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-DELUXE-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Deluxe EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
