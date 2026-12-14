# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-573dd59ab0` · Filter `full-atl105` · Selection `{"network": ["EDS"], "platform": ["BUYPASS"], "program": ["EBT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T15:24:57.229261+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T15:24:58.571878+00:00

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
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023185 |  | PASS | test_data/TD-TC-023185.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023186 |  | PASS | test_data/TD-TC-023186.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023187 |  | PASS | step 1: test_data/TD-TC-023187.step1.balance-inquiry.json; step 2: test_data/TD-TC-023187.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023188 |  | PASS | test_data/TD-TC-023188.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-023193 |  | PASS | test_data/TD-TC-023193.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-023194 |  | PASS | test_data/TD-TC-023194.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-023195 |  | PASS | step 1: test_data/TD-TC-023195.step1.balance-inquiry.json; step 2: test_data/TD-TC-023195.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-023196 |  | PASS | test_data/TD-TC-023196.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-023181 |  | PASS | test_data/TD-TC-023181.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-023182 |  | PASS | test_data/TD-TC-023182.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-023183 |  | PASS | step 1: test_data/TD-TC-023183.step1.balance-inquiry.json; step 2: test_data/TD-TC-023183.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-023189 |  | PASS | test_data/TD-TC-023189.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-023190 |  | PASS | test_data/TD-TC-023190.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-023191 |  | PASS | step 1: test_data/TD-TC-023191.step1.balance-inquiry.json; step 2: test_data/TD-TC-023191.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-023192 |  | PASS | test_data/TD-TC-023192.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023056 |  | PASS | test_data/TD-TC-023056.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023057 |  | PASS | test_data/TD-TC-023057.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023059 |  | PASS | test_data/TD-TC-023059.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023060 |  | PASS | test_data/TD-TC-023060.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023061 |  | PASS | test_data/TD-TC-023061.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023063 |  | PASS | test_data/TD-TC-023063.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023064 |  | PASS | test_data/TD-TC-023064.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023068 |  | PASS | test_data/TD-TC-023068.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023069 |  | PASS | test_data/TD-TC-023069.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023070 |  | PASS | test_data/TD-TC-023070.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023071 |  | PASS | test_data/TD-TC-023071.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023073 |  | PASS | step 1: test_data/TD-TC-023073.step1.purchase.json; step 2: test_data/TD-TC-023073.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023074 |  | PASS | step 1: test_data/TD-TC-023074.step1.purchase.json; step 2: test_data/TD-TC-023074.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023075 |  | PASS | step 1: test_data/TD-TC-023075.step1.purchase.json; step 2: test_data/TD-TC-023075.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023076 |  | PASS | step 1: test_data/TD-TC-023076.step1.purchase.json; step 2: test_data/TD-TC-023076.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023077 |  | PASS | step 1: test_data/TD-TC-023077.step1.purchase.json; step 2: test_data/TD-TC-023077.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023078 |  | PASS | step 1: test_data/TD-TC-023078.step1.purchase.json; step 2: test_data/TD-TC-023078.step2.timeout-reversal.json; step 3: test_data/TD-TC-023078.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023079 |  | PASS | step 1: test_data/TD-TC-023079.step1.purchase.json; step 2: test_data/TD-TC-023079.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023080 |  | PASS | step 1: test_data/TD-TC-023080.step1.purchase.json; step 2: test_data/TD-TC-023080.step2.timeout-reversal.json; step 3: test_data/TD-TC-023080.step3.timeout-reversal.json; step 4: test_data/TD-TC-023080.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023081 |  | PASS | step 1: test_data/TD-TC-023081.step1.purchase.json; step 2: test_data/TD-TC-023081.step2.reversal.json; step 3: test_data/TD-TC-023081.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023082 |  | PASS | step 1: test_data/TD-TC-023082.step1.purchase.json; step 2: test_data/TD-TC-023082.step2.timeout-reversal.json; step 3: test_data/TD-TC-023082.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023083 |  | PASS | step 1: test_data/TD-TC-023083.step1.purchase.json; step 2: test_data/TD-TC-023083.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023085 |  | PASS | test_data/TD-TC-023085.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023086 |  | PASS | test_data/TD-TC-023086.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023088 |  | PASS | test_data/TD-TC-023088.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023123 |  | PASS | test_data/TD-TC-023123.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023124 |  | PASS | test_data/TD-TC-023124.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023126 |  | PASS | test_data/TD-TC-023126.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023127 |  | PASS | test_data/TD-TC-023127.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023128 |  | PASS | test_data/TD-TC-023128.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023130 |  | PASS | test_data/TD-TC-023130.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023131 |  | PASS | test_data/TD-TC-023131.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023135 |  | PASS | test_data/TD-TC-023135.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023136 |  | PASS | test_data/TD-TC-023136.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023137 |  | PASS | test_data/TD-TC-023137.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023138 |  | PASS | test_data/TD-TC-023138.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023140 |  | PASS | test_data/TD-TC-023140.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023141 |  | PASS | step 1: test_data/TD-TC-023141.step1.purchase.json; step 2: test_data/TD-TC-023141.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023142 |  | PASS | step 1: test_data/TD-TC-023142.step1.purchase.json; step 2: test_data/TD-TC-023142.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023143 |  | PASS | step 1: test_data/TD-TC-023143.step1.purchase.json; step 2: test_data/TD-TC-023143.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023144 |  | PASS | step 1: test_data/TD-TC-023144.step1.purchase.json; step 2: test_data/TD-TC-023144.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023145 |  | PASS | step 1: test_data/TD-TC-023145.step1.purchase.json; step 2: test_data/TD-TC-023145.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023146 |  | PASS | step 1: test_data/TD-TC-023146.step1.purchase.json; step 2: test_data/TD-TC-023146.step2.timeout-reversal.json; step 3: test_data/TD-TC-023146.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023147 |  | PASS | step 1: test_data/TD-TC-023147.step1.purchase.json; step 2: test_data/TD-TC-023147.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023148 |  | PASS | step 1: test_data/TD-TC-023148.step1.purchase.json; step 2: test_data/TD-TC-023148.step2.timeout-reversal.json; step 3: test_data/TD-TC-023148.step3.timeout-reversal.json; step 4: test_data/TD-TC-023148.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023149 |  | PASS | step 1: test_data/TD-TC-023149.step1.purchase.json; step 2: test_data/TD-TC-023149.step2.reversal.json; step 3: test_data/TD-TC-023149.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023150 |  | PASS | step 1: test_data/TD-TC-023150.step1.purchase.json; step 2: test_data/TD-TC-023150.step2.timeout-reversal.json; step 3: test_data/TD-TC-023150.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023151 |  | PASS | step 1: test_data/TD-TC-023151.step1.purchase.json; step 2: test_data/TD-TC-023151.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023153 |  | PASS | test_data/TD-TC-023153.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023154 |  | PASS | test_data/TD-TC-023154.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023156 |  | PASS | test_data/TD-TC-023156.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023015 |  | PASS | test_data/TD-TC-023015.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023016 |  | PASS | test_data/TD-TC-023016.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023018 |  | PASS | test_data/TD-TC-023018.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023019 |  | PASS | test_data/TD-TC-023019.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023020 |  | PASS | test_data/TD-TC-023020.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023022 |  | PASS | test_data/TD-TC-023022.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023023 |  | PASS | test_data/TD-TC-023023.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023027 |  | PASS | test_data/TD-TC-023027.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023028 |  | PASS | test_data/TD-TC-023028.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023029 |  | PASS | test_data/TD-TC-023029.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023030 |  | PASS | test_data/TD-TC-023030.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023031 |  | PASS | test_data/TD-TC-023031.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023033 |  | PASS | test_data/TD-TC-023033.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023034 |  | PASS | test_data/TD-TC-023034.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023035 |  | PASS | step 1: test_data/TD-TC-023035.step1.purchase.json; step 2: test_data/TD-TC-023035.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023036 |  | PASS | step 1: test_data/TD-TC-023036.step1.purchase.json; step 2: test_data/TD-TC-023036.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023037 |  | PASS | step 1: test_data/TD-TC-023037.step1.purchase.json; step 2: test_data/TD-TC-023037.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023038 |  | PASS | step 1: test_data/TD-TC-023038.step1.purchase.json; step 2: test_data/TD-TC-023038.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023039 |  | PASS | step 1: test_data/TD-TC-023039.step1.purchase.json; step 2: test_data/TD-TC-023039.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023040 |  | PASS | step 1: test_data/TD-TC-023040.step1.purchase.json; step 2: test_data/TD-TC-023040.step2.timeout-reversal.json; step 3: test_data/TD-TC-023040.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023041 |  | PASS | step 1: test_data/TD-TC-023041.step1.purchase.json; step 2: test_data/TD-TC-023041.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023042 |  | PASS | step 1: test_data/TD-TC-023042.step1.purchase.json; step 2: test_data/TD-TC-023042.step2.timeout-reversal.json; step 3: test_data/TD-TC-023042.step3.timeout-reversal.json; step 4: test_data/TD-TC-023042.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023043 |  | PASS | step 1: test_data/TD-TC-023043.step1.purchase.json; step 2: test_data/TD-TC-023043.step2.reversal.json; step 3: test_data/TD-TC-023043.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023044 |  | PASS | step 1: test_data/TD-TC-023044.step1.purchase.json; step 2: test_data/TD-TC-023044.step2.timeout-reversal.json; step 3: test_data/TD-TC-023044.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023045 |  | PASS | step 1: test_data/TD-TC-023045.step1.purchase.json; step 2: test_data/TD-TC-023045.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023048 |  | PASS | test_data/TD-TC-023048.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023050 |  | PASS | test_data/TD-TC-023050.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023051 |  | PASS | test_data/TD-TC-023051.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023052 |  | PASS | test_data/TD-TC-023052.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023053 |  | PASS | test_data/TD-TC-023053.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023054 |  | PASS | test_data/TD-TC-023054.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023055 |  | PASS | test_data/TD-TC-023055.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023089 |  | PASS | test_data/TD-TC-023089.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023090 |  | PASS | test_data/TD-TC-023090.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023092 |  | PASS | test_data/TD-TC-023092.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023093 |  | PASS | test_data/TD-TC-023093.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023094 |  | PASS | test_data/TD-TC-023094.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023096 |  | PASS | test_data/TD-TC-023096.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023097 |  | PASS | test_data/TD-TC-023097.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023101 |  | PASS | test_data/TD-TC-023101.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023102 |  | PASS | test_data/TD-TC-023102.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023103 |  | PASS | test_data/TD-TC-023103.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023104 |  | PASS | test_data/TD-TC-023104.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023106 |  | PASS | test_data/TD-TC-023106.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023107 |  | PASS | step 1: test_data/TD-TC-023107.step1.purchase.json; step 2: test_data/TD-TC-023107.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023108 |  | PASS | step 1: test_data/TD-TC-023108.step1.purchase.json; step 2: test_data/TD-TC-023108.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023109 |  | PASS | step 1: test_data/TD-TC-023109.step1.purchase.json; step 2: test_data/TD-TC-023109.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023110 |  | PASS | step 1: test_data/TD-TC-023110.step1.purchase.json; step 2: test_data/TD-TC-023110.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023111 |  | PASS | step 1: test_data/TD-TC-023111.step1.purchase.json; step 2: test_data/TD-TC-023111.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023112 |  | PASS | step 1: test_data/TD-TC-023112.step1.purchase.json; step 2: test_data/TD-TC-023112.step2.timeout-reversal.json; step 3: test_data/TD-TC-023112.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023113 |  | PASS | step 1: test_data/TD-TC-023113.step1.purchase.json; step 2: test_data/TD-TC-023113.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023114 |  | PASS | step 1: test_data/TD-TC-023114.step1.purchase.json; step 2: test_data/TD-TC-023114.step2.timeout-reversal.json; step 3: test_data/TD-TC-023114.step3.timeout-reversal.json; step 4: test_data/TD-TC-023114.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023115 |  | PASS | step 1: test_data/TD-TC-023115.step1.purchase.json; step 2: test_data/TD-TC-023115.step2.reversal.json; step 3: test_data/TD-TC-023115.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023116 |  | PASS | step 1: test_data/TD-TC-023116.step1.purchase.json; step 2: test_data/TD-TC-023116.step2.timeout-reversal.json; step 3: test_data/TD-TC-023116.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023117 |  | PASS | step 1: test_data/TD-TC-023117.step1.purchase.json; step 2: test_data/TD-TC-023117.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023119 |  | PASS | test_data/TD-TC-023119.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023120 |  | PASS | test_data/TD-TC-023120.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL | business_scenario | request | TC-023122 |  | PASS | test_data/TD-TC-023122.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023163 |  | PASS | test_data/TD-TC-023163.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023164 |  | PASS | test_data/TD-TC-023164.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023165 |  | PASS | step 1: test_data/TD-TC-023165.step1.return.json; step 2: test_data/TD-TC-023165.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023166 |  | PASS | step 1: test_data/TD-TC-023166.step1.return.json; step 2: test_data/TD-TC-023166.step2.void-return.json; step 3: test_data/TD-TC-023166.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023167 |  | PASS | step 1: test_data/TD-TC-023167.step1.return.json; step 2: test_data/TD-TC-023167.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023168 |  | PASS | test_data/TD-TC-023168.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-023175 |  | PASS | test_data/TD-TC-023175.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-023176 |  | PASS | test_data/TD-TC-023176.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-023177 |  | PASS | step 1: test_data/TD-TC-023177.step1.return.json; step 2: test_data/TD-TC-023177.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-023178 |  | PASS | step 1: test_data/TD-TC-023178.step1.return.json; step 2: test_data/TD-TC-023178.step2.void-return.json; step 3: test_data/TD-TC-023178.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-023179 |  | PASS | step 1: test_data/TD-TC-023179.step1.return.json; step 2: test_data/TD-TC-023179.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-023180 |  | PASS | test_data/TD-TC-023180.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-023197 |  | PASS | test_data/TD-TC-023197.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-MAGSTRIPE | business_scenario | request | TC-023157 |  | PASS | test_data/TD-TC-023157.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-MAGSTRIPE | business_scenario | request | TC-023158 |  | PASS | test_data/TD-TC-023158.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-MAGSTRIPE | business_scenario | request | TC-023159 |  | PASS | step 1: test_data/TD-TC-023159.step1.return.json; step 2: test_data/TD-TC-023159.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-MAGSTRIPE | business_scenario | request | TC-023160 |  | PASS | step 1: test_data/TD-TC-023160.step1.return.json; step 2: test_data/TD-TC-023160.step2.void-return.json; step 3: test_data/TD-TC-023160.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-MAGSTRIPE | business_scenario | request | TC-023161 |  | PASS | step 1: test_data/TD-TC-023161.step1.return.json; step 2: test_data/TD-TC-023161.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-MANUAL | business_scenario | request | TC-023169 |  | PASS | test_data/TD-TC-023169.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-MANUAL | business_scenario | request | TC-023170 |  | PASS | test_data/TD-TC-023170.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-MANUAL | business_scenario | request | TC-023171 |  | PASS | step 1: test_data/TD-TC-023171.step1.return.json; step 2: test_data/TD-TC-023171.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-MANUAL | business_scenario | request | TC-023172 |  | PASS | step 1: test_data/TD-TC-023172.step1.return.json; step 2: test_data/TD-TC-023172.step2.void-return.json; step 3: test_data/TD-TC-023172.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-MANUAL | business_scenario | request | TC-023173 |  | PASS | step 1: test_data/TD-TC-023173.step1.return.json; step 2: test_data/TD-TC-023173.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-MANUAL | business_scenario | request | TC-023174 |  | PASS | test_data/TD-TC-023174.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-4434BE16 | BUYPASS ATL105 EDS EBT | TS-ATL105-EBT-EDS-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-4434BE16 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 EDS EBT
Segment `UNMAPPED` · Source page 513 · Derivation `business_requirement`

- **TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 EDS EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023185** — BUYPASS ATL105 EDS EBT Balance Inquiry – Contactless Magnetic Stripe — TC-023185 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023185.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-023186** — BUYPASS ATL105 EDS EBT Balance Inquiry – Contactless Magnetic Stripe — TC-023186 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023186.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-023187** — BUYPASS ATL105 EDS EBT Balance Inquiry – Contactless Magnetic Stripe — TC-023187 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023187.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-023187.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023187.step2.totals.json`
  - **TC-023188** — BUYPASS ATL105 EDS EBT Balance Inquiry – Contactless Magnetic Stripe — TC-023188 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023188.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 EDS EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 EDS EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 EDS EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 EDS EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 EDS EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 EDS EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023193** — BUYPASS ATL105 EDS EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-023193 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023193.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-023194** — BUYPASS ATL105 EDS EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-023194 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023194.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-023195** — BUYPASS ATL105 EDS EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-023195 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023195.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-023195.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023195.step2.totals.json`
  - **TC-023196** — BUYPASS ATL105 EDS EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-023196 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023196.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 EDS EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 EDS EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 EDS EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 EDS EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 EDS EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 EDS EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023181** — BUYPASS ATL105 EDS EBT Balance Inquiry – Magnetic Stripe — TC-023181 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023181.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-023182** — BUYPASS ATL105 EDS EBT Balance Inquiry – Magnetic Stripe — TC-023182 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023182.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-023183** — BUYPASS ATL105 EDS EBT Balance Inquiry – Magnetic Stripe — TC-023183 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023183.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-023183.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023183.step2.totals.json`
- **TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 EDS EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 EDS EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 EDS EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 EDS EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 EDS EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MANUAL** — BUYPASS ATL105 EDS EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023189** — BUYPASS ATL105 EDS EBT Balance Inquiry – Manual / Keyed — TC-023189 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023189.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-023190** — BUYPASS ATL105 EDS EBT Balance Inquiry – Manual / Keyed — TC-023190 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023190.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-023191** — BUYPASS ATL105 EDS EBT Balance Inquiry – Manual / Keyed — TC-023191 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023191.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-023191.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023191.step2.totals.json`
  - **TC-023192** — BUYPASS ATL105 EDS EBT Balance Inquiry – Manual / Keyed — TC-023192 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023192.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 EDS EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MANUAL@MCC_6051** — BUYPASS ATL105 EDS EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MANUAL@MCC_6211** — BUYPASS ATL105 EDS EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 EDS EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 EDS EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023056** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023056 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023056.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023057** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023057 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023057.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023059** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023059 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023059.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023060** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023060 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023060.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023061** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023061 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023061.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023063** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023063 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023063.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023064** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023064 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023064.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023068** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023068 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023068.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023069** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023069 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023069.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023070** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023070 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023070.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023071** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023071 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023071.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023073** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023073 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023073.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023073.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023073.step2.reversal.json`
  - **TC-023074** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023074 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023074.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023074.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023074.step2.timeout-reversal.json`
  - **TC-023075** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023075 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023075.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023075.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-023075.step2.void.json`
  - **TC-023076** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023076 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023076.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023076.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023076.step2.timeout-reversal.json`
  - **TC-023077** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023077 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023077.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023077.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-023077.step2.split-tender.json`
  - **TC-023078** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023078 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023078.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023078.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023078.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-023078.step3.purchase.json`
  - **TC-023079** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023079 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023079.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023079.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023079.step2.timeout-reversal.json`
  - **TC-023080** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023080 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023080.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023080.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023080.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023080.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023080.step4.timeout-reversal.json`
  - **TC-023081** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023081 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023081.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023081.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023081.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023081.step3.totals.json`
  - **TC-023082** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023082 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023082.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023082.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023082.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023082.step3.totals.json`
  - **TC-023083** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023083 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023083.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023083.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023083.step2.totals.json`
  - **TC-023085** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023085 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023085.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023086** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023086 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023086.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023088** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe — TC-023088 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023088.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023123** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023123 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023123.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023124** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023124 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023124.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023126** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023126 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023126.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023127** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023127 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023127.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023128** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023128 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023128.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023130** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023130 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023130.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023131** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023131 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023131.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023135** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023135 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023135.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023136** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023136 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023136.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023137** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023137 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023137.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023138** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023138 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023138.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023140** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023140 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023140.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023141** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023141 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023141.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023141.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023141.step2.reversal.json`
  - **TC-023142** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023142 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023142.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023142.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023142.step2.timeout-reversal.json`
  - **TC-023143** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023143 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023143.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023143.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-023143.step2.void.json`
  - **TC-023144** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023144 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023144.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023144.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023144.step2.timeout-reversal.json`
  - **TC-023145** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023145 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023145.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023145.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-023145.step2.split-tender.json`
  - **TC-023146** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023146 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023146.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023146.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023146.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-023146.step3.purchase.json`
  - **TC-023147** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023147 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023147.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023147.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023147.step2.timeout-reversal.json`
  - **TC-023148** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023148 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023148.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023148.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023148.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023148.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023148.step4.timeout-reversal.json`
  - **TC-023149** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023149 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023149.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023149.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023149.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023149.step3.totals.json`
  - **TC-023150** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023150 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023150.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023150.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023150.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023150.step3.totals.json`
  - **TC-023151** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023151 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023151.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023151.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023151.step2.totals.json`
  - **TC-023153** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023153 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023153.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023154** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023154 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023154.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023156** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-023156 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023156.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 EDS EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023015** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023015 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023015.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023016** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023016 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023016.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023018** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023018 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023018.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023019** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023019 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023019.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023020** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023020 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023020.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023022** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023022 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023022.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023023** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023023 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023023.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023027** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023027 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023027.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023028** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023028 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023028.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023029** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023029 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023029.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023030** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023030 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023030.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023031** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023031 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023031.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023033** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023033 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023033.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023034** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023034 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023034.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023035** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023035 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023035.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023035.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023035.step2.reversal.json`
  - **TC-023036** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023036 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023036.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023036.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023036.step2.timeout-reversal.json`
  - **TC-023037** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023037 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023037.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023037.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-023037.step2.void.json`
  - **TC-023038** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023038 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023038.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023038.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023038.step2.timeout-reversal.json`
  - **TC-023039** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023039 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023039.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023039.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-023039.step2.split-tender.json`
  - **TC-023040** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023040 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023040.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023040.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023040.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-023040.step3.purchase.json`
  - **TC-023041** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023041 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023041.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023041.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023041.step2.timeout-reversal.json`
  - **TC-023042** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023042 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023042.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023042.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023042.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023042.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023042.step4.timeout-reversal.json`
  - **TC-023043** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023043 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023043.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023043.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023043.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023043.step3.totals.json`
  - **TC-023044** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023044 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023044.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023044.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023044.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023044.step3.totals.json`
  - **TC-023045** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023045 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023045.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023045.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023045.step2.totals.json`
  - **TC-023048** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023048 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023048.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023050** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023050 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023050.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023051** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023051 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023051.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023052** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023052 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023052.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023053** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023053 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023053.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023054** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023054 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023054.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023055** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe — TC-023055 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023055.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 EDS EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-MANUAL** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023089** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023089 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023089.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023090** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023090 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023090.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023092** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023092 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023092.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023093** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023093 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023093.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023094** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023094 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023094.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023096** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023096 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023096.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023097** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023097 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023097.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023101** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023101 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023101.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023102** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023102 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023102.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023103** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023103 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023103.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023104** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023104 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023104.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023106** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023106 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023106.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023107** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023107 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023107.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023107.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023107.step2.reversal.json`
  - **TC-023108** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023108 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023108.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023108.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023108.step2.timeout-reversal.json`
  - **TC-023109** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023109 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023109.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023109.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-023109.step2.void.json`
  - **TC-023110** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023110 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023110.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023110.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023110.step2.timeout-reversal.json`
  - **TC-023111** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023111 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023111.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023111.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-023111.step2.split-tender.json`
  - **TC-023112** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023112 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023112.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023112.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023112.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-023112.step3.purchase.json`
  - **TC-023113** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023113 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023113.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023113.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023113.step2.timeout-reversal.json`
  - **TC-023114** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023114 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023114.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023114.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023114.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023114.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023114.step4.timeout-reversal.json`
  - **TC-023115** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023115 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023115.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023115.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023115.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023115.step3.totals.json`
  - **TC-023116** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023116 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023116.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023116.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023116.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023116.step3.totals.json`
  - **TC-023117** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023117 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023117.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023117.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023117.step2.totals.json`
  - **TC-023119** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023119 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023119.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023120** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023120 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023120.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023122** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed — TC-023122 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023122.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-EDS-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 EDS EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023163** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Magnetic Stripe — TC-023163 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023163.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023164** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Magnetic Stripe — TC-023164 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023164.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023165** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Magnetic Stripe — TC-023165 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023165.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023165.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-023165.step2.void-return.json`
  - **TC-023166** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Magnetic Stripe — TC-023166 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023166.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023166.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-023166.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023166.step3.totals.json`
  - **TC-023167** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Magnetic Stripe — TC-023167 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023167.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023167.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023167.step2.totals.json`
  - **TC-023168** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Magnetic Stripe — TC-023168 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023168.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023175** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Mobile Commerce Device — TC-023175 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023175.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023176** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Mobile Commerce Device — TC-023176 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023176.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023177** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Mobile Commerce Device — TC-023177 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023177.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023177.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-023177.step2.void-return.json`
  - **TC-023178** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Mobile Commerce Device — TC-023178 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023178.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023178.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-023178.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023178.step3.totals.json`
  - **TC-023179** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Mobile Commerce Device — TC-023179 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023179.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023179.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023179.step2.totals.json`
  - **TC-023180** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Mobile Commerce Device — TC-023180 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023180.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023197** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Mobile Commerce Device — TC-023197 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023197.json` — 3 segments, 20 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 000000000` (deliberate_violation, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 132` (spec_derived, pNone)
- **TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 EDS EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-RETURN-MAGSTRIPE** — BUYPASS ATL105 EDS EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023157** — BUYPASS ATL105 EDS EBT Merchandise Return – Magnetic Stripe — TC-023157 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023157.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023158** — BUYPASS ATL105 EDS EBT Merchandise Return – Magnetic Stripe — TC-023158 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023158.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023159** — BUYPASS ATL105 EDS EBT Merchandise Return – Magnetic Stripe — TC-023159 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023159.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023159.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-023159.step2.void-return.json`
  - **TC-023160** — BUYPASS ATL105 EDS EBT Merchandise Return – Magnetic Stripe — TC-023160 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023160.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023160.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-023160.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023160.step3.totals.json`
  - **TC-023161** — BUYPASS ATL105 EDS EBT Merchandise Return – Magnetic Stripe — TC-023161 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023161.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023161.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023161.step2.totals.json`
- **TS-ATL105-EBT-EDS-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 EDS EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 EDS EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 EDS EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 EDS EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 EDS EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 EDS EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-RETURN-MANUAL** — BUYPASS ATL105 EDS EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023169** — BUYPASS ATL105 EDS EBT Merchandise Return – Manual / Keyed — TC-023169 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023169.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023170** — BUYPASS ATL105 EDS EBT Merchandise Return – Manual / Keyed — TC-023170 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023170.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023171** — BUYPASS ATL105 EDS EBT Merchandise Return – Manual / Keyed — TC-023171 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023171.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023171.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-023171.step2.void-return.json`
  - **TC-023172** — BUYPASS ATL105 EDS EBT Merchandise Return – Manual / Keyed — TC-023172 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023172.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023172.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-023172.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023172.step3.totals.json`
  - **TC-023173** — BUYPASS ATL105 EDS EBT Merchandise Return – Manual / Keyed — TC-023173 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023173.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023173.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023173.step2.totals.json`
  - **TC-023174** — BUYPASS ATL105 EDS EBT Merchandise Return – Manual / Keyed — TC-023174 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023174.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-EDS-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 EDS EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 EDS EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 EDS EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 EDS EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 EDS EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-EDS-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 EDS EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
