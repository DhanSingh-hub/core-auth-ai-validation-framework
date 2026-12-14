# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-27668b9566` · Filter `full-atl105` · Selection `{"network": ["TRANSACTIVE_EBT_ILLINOIS"], "platform": ["BUYPASS"], "program": ["EBT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T14:53:11.603724+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T14:53:13.000367+00:00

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
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019285 |  | PASS | test_data/TD-TC-019285.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019286 |  | PASS | test_data/TD-TC-019286.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019287 |  | PASS | step 1: test_data/TD-TC-019287.step1.balance-inquiry.json; step 2: test_data/TD-TC-019287.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019288 |  | PASS | test_data/TD-TC-019288.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-019293 |  | PASS | test_data/TD-TC-019293.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-019294 |  | PASS | test_data/TD-TC-019294.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-019295 |  | PASS | step 1: test_data/TD-TC-019295.step1.balance-inquiry.json; step 2: test_data/TD-TC-019295.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-019296 |  | PASS | test_data/TD-TC-019296.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-019281 |  | PASS | test_data/TD-TC-019281.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-019282 |  | PASS | test_data/TD-TC-019282.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-019283 |  | PASS | step 1: test_data/TD-TC-019283.step1.balance-inquiry.json; step 2: test_data/TD-TC-019283.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-019289 |  | PASS | test_data/TD-TC-019289.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-019290 |  | PASS | test_data/TD-TC-019290.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-019291 |  | PASS | step 1: test_data/TD-TC-019291.step1.balance-inquiry.json; step 2: test_data/TD-TC-019291.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-019292 |  | PASS | test_data/TD-TC-019292.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019156 |  | PASS | test_data/TD-TC-019156.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019157 |  | PASS | test_data/TD-TC-019157.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019159 |  | PASS | test_data/TD-TC-019159.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019160 |  | PASS | test_data/TD-TC-019160.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019161 |  | PASS | test_data/TD-TC-019161.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019163 |  | PASS | test_data/TD-TC-019163.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019164 |  | PASS | test_data/TD-TC-019164.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019168 |  | PASS | test_data/TD-TC-019168.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019169 |  | PASS | test_data/TD-TC-019169.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019170 |  | PASS | test_data/TD-TC-019170.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019171 |  | PASS | test_data/TD-TC-019171.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019173 |  | PASS | step 1: test_data/TD-TC-019173.step1.purchase.json; step 2: test_data/TD-TC-019173.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019174 |  | PASS | step 1: test_data/TD-TC-019174.step1.purchase.json; step 2: test_data/TD-TC-019174.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019175 |  | PASS | step 1: test_data/TD-TC-019175.step1.purchase.json; step 2: test_data/TD-TC-019175.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019176 |  | PASS | step 1: test_data/TD-TC-019176.step1.purchase.json; step 2: test_data/TD-TC-019176.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019177 |  | PASS | step 1: test_data/TD-TC-019177.step1.purchase.json; step 2: test_data/TD-TC-019177.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019178 |  | PASS | step 1: test_data/TD-TC-019178.step1.purchase.json; step 2: test_data/TD-TC-019178.step2.timeout-reversal.json; step 3: test_data/TD-TC-019178.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019179 |  | PASS | step 1: test_data/TD-TC-019179.step1.purchase.json; step 2: test_data/TD-TC-019179.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019180 |  | PASS | step 1: test_data/TD-TC-019180.step1.purchase.json; step 2: test_data/TD-TC-019180.step2.timeout-reversal.json; step 3: test_data/TD-TC-019180.step3.timeout-reversal.json; step 4: test_data/TD-TC-019180.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019181 |  | PASS | step 1: test_data/TD-TC-019181.step1.purchase.json; step 2: test_data/TD-TC-019181.step2.reversal.json; step 3: test_data/TD-TC-019181.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019182 |  | PASS | step 1: test_data/TD-TC-019182.step1.purchase.json; step 2: test_data/TD-TC-019182.step2.timeout-reversal.json; step 3: test_data/TD-TC-019182.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019183 |  | PASS | step 1: test_data/TD-TC-019183.step1.purchase.json; step 2: test_data/TD-TC-019183.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019185 |  | PASS | test_data/TD-TC-019185.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019186 |  | PASS | test_data/TD-TC-019186.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019188 |  | PASS | test_data/TD-TC-019188.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019223 |  | PASS | test_data/TD-TC-019223.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019224 |  | PASS | test_data/TD-TC-019224.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019226 |  | PASS | test_data/TD-TC-019226.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019227 |  | PASS | test_data/TD-TC-019227.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019228 |  | PASS | test_data/TD-TC-019228.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019230 |  | PASS | test_data/TD-TC-019230.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019231 |  | PASS | test_data/TD-TC-019231.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019235 |  | PASS | test_data/TD-TC-019235.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019236 |  | PASS | test_data/TD-TC-019236.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019237 |  | PASS | test_data/TD-TC-019237.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019238 |  | PASS | test_data/TD-TC-019238.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019240 |  | PASS | test_data/TD-TC-019240.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019241 |  | PASS | step 1: test_data/TD-TC-019241.step1.purchase.json; step 2: test_data/TD-TC-019241.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019242 |  | PASS | step 1: test_data/TD-TC-019242.step1.purchase.json; step 2: test_data/TD-TC-019242.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019243 |  | PASS | step 1: test_data/TD-TC-019243.step1.purchase.json; step 2: test_data/TD-TC-019243.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019244 |  | PASS | step 1: test_data/TD-TC-019244.step1.purchase.json; step 2: test_data/TD-TC-019244.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019245 |  | PASS | step 1: test_data/TD-TC-019245.step1.purchase.json; step 2: test_data/TD-TC-019245.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019246 |  | PASS | step 1: test_data/TD-TC-019246.step1.purchase.json; step 2: test_data/TD-TC-019246.step2.timeout-reversal.json; step 3: test_data/TD-TC-019246.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019247 |  | PASS | step 1: test_data/TD-TC-019247.step1.purchase.json; step 2: test_data/TD-TC-019247.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019248 |  | PASS | step 1: test_data/TD-TC-019248.step1.purchase.json; step 2: test_data/TD-TC-019248.step2.timeout-reversal.json; step 3: test_data/TD-TC-019248.step3.timeout-reversal.json; step 4: test_data/TD-TC-019248.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019249 |  | PASS | step 1: test_data/TD-TC-019249.step1.purchase.json; step 2: test_data/TD-TC-019249.step2.reversal.json; step 3: test_data/TD-TC-019249.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019250 |  | PASS | step 1: test_data/TD-TC-019250.step1.purchase.json; step 2: test_data/TD-TC-019250.step2.timeout-reversal.json; step 3: test_data/TD-TC-019250.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019251 |  | PASS | step 1: test_data/TD-TC-019251.step1.purchase.json; step 2: test_data/TD-TC-019251.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019253 |  | PASS | test_data/TD-TC-019253.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019254 |  | PASS | test_data/TD-TC-019254.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-019256 |  | PASS | test_data/TD-TC-019256.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019115 |  | PASS | test_data/TD-TC-019115.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019116 |  | PASS | test_data/TD-TC-019116.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019118 |  | PASS | test_data/TD-TC-019118.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019119 |  | PASS | test_data/TD-TC-019119.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019120 |  | PASS | test_data/TD-TC-019120.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019122 |  | PASS | test_data/TD-TC-019122.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019123 |  | PASS | test_data/TD-TC-019123.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019127 |  | PASS | test_data/TD-TC-019127.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019128 |  | PASS | test_data/TD-TC-019128.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019129 |  | PASS | test_data/TD-TC-019129.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019130 |  | PASS | test_data/TD-TC-019130.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019131 |  | PASS | test_data/TD-TC-019131.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019133 |  | PASS | test_data/TD-TC-019133.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019134 |  | PASS | test_data/TD-TC-019134.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019135 |  | PASS | step 1: test_data/TD-TC-019135.step1.purchase.json; step 2: test_data/TD-TC-019135.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019136 |  | PASS | step 1: test_data/TD-TC-019136.step1.purchase.json; step 2: test_data/TD-TC-019136.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019137 |  | PASS | step 1: test_data/TD-TC-019137.step1.purchase.json; step 2: test_data/TD-TC-019137.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019138 |  | PASS | step 1: test_data/TD-TC-019138.step1.purchase.json; step 2: test_data/TD-TC-019138.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019139 |  | PASS | step 1: test_data/TD-TC-019139.step1.purchase.json; step 2: test_data/TD-TC-019139.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019140 |  | PASS | step 1: test_data/TD-TC-019140.step1.purchase.json; step 2: test_data/TD-TC-019140.step2.timeout-reversal.json; step 3: test_data/TD-TC-019140.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019141 |  | PASS | step 1: test_data/TD-TC-019141.step1.purchase.json; step 2: test_data/TD-TC-019141.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019142 |  | PASS | step 1: test_data/TD-TC-019142.step1.purchase.json; step 2: test_data/TD-TC-019142.step2.timeout-reversal.json; step 3: test_data/TD-TC-019142.step3.timeout-reversal.json; step 4: test_data/TD-TC-019142.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019143 |  | PASS | step 1: test_data/TD-TC-019143.step1.purchase.json; step 2: test_data/TD-TC-019143.step2.reversal.json; step 3: test_data/TD-TC-019143.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019144 |  | PASS | step 1: test_data/TD-TC-019144.step1.purchase.json; step 2: test_data/TD-TC-019144.step2.timeout-reversal.json; step 3: test_data/TD-TC-019144.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019145 |  | PASS | step 1: test_data/TD-TC-019145.step1.purchase.json; step 2: test_data/TD-TC-019145.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019148 |  | PASS | test_data/TD-TC-019148.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019150 |  | PASS | test_data/TD-TC-019150.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019151 |  | PASS | test_data/TD-TC-019151.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019152 |  | PASS | test_data/TD-TC-019152.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019153 |  | PASS | test_data/TD-TC-019153.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019154 |  | PASS | test_data/TD-TC-019154.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-019155 |  | PASS | test_data/TD-TC-019155.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019189 |  | PASS | test_data/TD-TC-019189.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019190 |  | PASS | test_data/TD-TC-019190.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019192 |  | PASS | test_data/TD-TC-019192.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019193 |  | PASS | test_data/TD-TC-019193.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019194 |  | PASS | test_data/TD-TC-019194.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019196 |  | PASS | test_data/TD-TC-019196.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019197 |  | PASS | test_data/TD-TC-019197.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019201 |  | PASS | test_data/TD-TC-019201.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019202 |  | PASS | test_data/TD-TC-019202.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019203 |  | PASS | test_data/TD-TC-019203.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019204 |  | PASS | test_data/TD-TC-019204.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019206 |  | PASS | test_data/TD-TC-019206.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019207 |  | PASS | step 1: test_data/TD-TC-019207.step1.purchase.json; step 2: test_data/TD-TC-019207.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019208 |  | PASS | step 1: test_data/TD-TC-019208.step1.purchase.json; step 2: test_data/TD-TC-019208.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019209 |  | PASS | step 1: test_data/TD-TC-019209.step1.purchase.json; step 2: test_data/TD-TC-019209.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019210 |  | PASS | step 1: test_data/TD-TC-019210.step1.purchase.json; step 2: test_data/TD-TC-019210.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019211 |  | PASS | step 1: test_data/TD-TC-019211.step1.purchase.json; step 2: test_data/TD-TC-019211.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019212 |  | PASS | step 1: test_data/TD-TC-019212.step1.purchase.json; step 2: test_data/TD-TC-019212.step2.timeout-reversal.json; step 3: test_data/TD-TC-019212.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019213 |  | PASS | step 1: test_data/TD-TC-019213.step1.purchase.json; step 2: test_data/TD-TC-019213.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019214 |  | PASS | step 1: test_data/TD-TC-019214.step1.purchase.json; step 2: test_data/TD-TC-019214.step2.timeout-reversal.json; step 3: test_data/TD-TC-019214.step3.timeout-reversal.json; step 4: test_data/TD-TC-019214.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019215 |  | PASS | step 1: test_data/TD-TC-019215.step1.purchase.json; step 2: test_data/TD-TC-019215.step2.reversal.json; step 3: test_data/TD-TC-019215.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019216 |  | PASS | step 1: test_data/TD-TC-019216.step1.purchase.json; step 2: test_data/TD-TC-019216.step2.timeout-reversal.json; step 3: test_data/TD-TC-019216.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019217 |  | PASS | step 1: test_data/TD-TC-019217.step1.purchase.json; step 2: test_data/TD-TC-019217.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019219 |  | PASS | test_data/TD-TC-019219.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019220 |  | PASS | test_data/TD-TC-019220.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL | business_scenario | request | TC-019222 |  | PASS | test_data/TD-TC-019222.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019263 |  | PASS | test_data/TD-TC-019263.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019264 |  | PASS | test_data/TD-TC-019264.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019265 |  | PASS | step 1: test_data/TD-TC-019265.step1.return.json; step 2: test_data/TD-TC-019265.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019266 |  | PASS | step 1: test_data/TD-TC-019266.step1.return.json; step 2: test_data/TD-TC-019266.step2.void-return.json; step 3: test_data/TD-TC-019266.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019267 |  | PASS | step 1: test_data/TD-TC-019267.step1.return.json; step 2: test_data/TD-TC-019267.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-019268 |  | PASS | test_data/TD-TC-019268.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019275 |  | PASS | test_data/TD-TC-019275.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019276 |  | PASS | test_data/TD-TC-019276.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019277 |  | PASS | step 1: test_data/TD-TC-019277.step1.return.json; step 2: test_data/TD-TC-019277.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019278 |  | PASS | step 1: test_data/TD-TC-019278.step1.return.json; step 2: test_data/TD-TC-019278.step2.void-return.json; step 3: test_data/TD-TC-019278.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019279 |  | PASS | step 1: test_data/TD-TC-019279.step1.return.json; step 2: test_data/TD-TC-019279.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019280 |  | PASS | test_data/TD-TC-019280.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-019297 |  | PASS | test_data/TD-TC-019297.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MAGSTRIPE | business_scenario | request | TC-019257 |  | PASS | test_data/TD-TC-019257.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MAGSTRIPE | business_scenario | request | TC-019258 |  | PASS | test_data/TD-TC-019258.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MAGSTRIPE | business_scenario | request | TC-019259 |  | PASS | step 1: test_data/TD-TC-019259.step1.return.json; step 2: test_data/TD-TC-019259.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MAGSTRIPE | business_scenario | request | TC-019260 |  | PASS | step 1: test_data/TD-TC-019260.step1.return.json; step 2: test_data/TD-TC-019260.step2.void-return.json; step 3: test_data/TD-TC-019260.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MAGSTRIPE | business_scenario | request | TC-019261 |  | PASS | step 1: test_data/TD-TC-019261.step1.return.json; step 2: test_data/TD-TC-019261.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MANUAL | business_scenario | request | TC-019269 |  | PASS | test_data/TD-TC-019269.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MANUAL | business_scenario | request | TC-019270 |  | PASS | test_data/TD-TC-019270.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MANUAL | business_scenario | request | TC-019271 |  | PASS | step 1: test_data/TD-TC-019271.step1.return.json; step 2: test_data/TD-TC-019271.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MANUAL | business_scenario | request | TC-019272 |  | PASS | step 1: test_data/TD-TC-019272.step1.return.json; step 2: test_data/TD-TC-019272.step2.void-return.json; step 3: test_data/TD-TC-019272.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MANUAL | business_scenario | request | TC-019273 |  | PASS | step 1: test_data/TD-TC-019273.step1.return.json; step 2: test_data/TD-TC-019273.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MANUAL | business_scenario | request | TC-019274 |  | PASS | test_data/TD-TC-019274.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-992A0181 | BUYPASS ATL105 Transactive EBT (Illinois) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-992A0181 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Transactive EBT (Illinois) EBT
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019285** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Contactless Magnetic Stripe — TC-019285 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019285.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019286** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Contactless Magnetic Stripe — TC-019286 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019286.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019287** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Contactless Magnetic Stripe — TC-019287 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019287.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-019287.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019287.step2.totals.json`
  - **TC-019288** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Contactless Magnetic Stripe — TC-019288 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019288.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019293** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-019293 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019293.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019294** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-019294 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019294.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019295** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-019295 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019295.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-019295.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019295.step2.totals.json`
  - **TC-019296** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-019296 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019296.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019281** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Magnetic Stripe — TC-019281 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019281.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019282** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Magnetic Stripe — TC-019282 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019282.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019283** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Magnetic Stripe — TC-019283 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019283.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-019283.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019283.step2.totals.json`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MANUAL** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019289** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Manual / Keyed — TC-019289 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019289.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019290** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Manual / Keyed — TC-019290 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019290.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-019291** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Manual / Keyed — TC-019291 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019291.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-019291.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019291.step2.totals.json`
  - **TC-019292** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Manual / Keyed — TC-019292 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019292.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MANUAL@MCC_6051** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MANUAL@MCC_6211** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019156** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019156 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019156.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019157** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019157 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019157.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019159** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019159 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019159.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019160** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019160 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019160.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019161** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019161 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019161.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019163** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019163 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019163.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019164** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019164 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019164.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019168** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019168 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019168.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019169** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019169 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019169.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019170** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019170 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019170.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019171** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019171 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019171.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019173** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019173 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019173.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019173.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019173.step2.reversal.json`
  - **TC-019174** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019174 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019174.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019174.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019174.step2.timeout-reversal.json`
  - **TC-019175** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019175 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019175.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019175.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-019175.step2.void.json`
  - **TC-019176** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019176 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019176.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019176.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019176.step2.timeout-reversal.json`
  - **TC-019177** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019177 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019177.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019177.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-019177.step2.split-tender.json`
  - **TC-019178** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019178 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019178.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019178.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019178.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-019178.step3.purchase.json`
  - **TC-019179** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019179 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019179.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019179.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019179.step2.timeout-reversal.json`
  - **TC-019180** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019180 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019180.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019180.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019180.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019180.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019180.step4.timeout-reversal.json`
  - **TC-019181** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019181 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019181.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019181.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019181.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019181.step3.totals.json`
  - **TC-019182** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019182 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019182.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019182.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019182.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019182.step3.totals.json`
  - **TC-019183** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019183 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019183.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019183.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019183.step2.totals.json`
  - **TC-019185** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019185 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019185.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019186** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019186 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019186.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019188** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-019188 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019188.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019223** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019223 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019223.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019224** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019224 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019224.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019226** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019226 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019226.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019227** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019227 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019227.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019228** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019228 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019228.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019230** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019230 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019230.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019231** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019231 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019231.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019235** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019235 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019235.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019236** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019236 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019236.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019237** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019237 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019237.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019238** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019238 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019238.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019240** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019240 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019240.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019241** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019241 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019241.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019241.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019241.step2.reversal.json`
  - **TC-019242** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019242 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019242.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019242.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019242.step2.timeout-reversal.json`
  - **TC-019243** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019243 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019243.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019243.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-019243.step2.void.json`
  - **TC-019244** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019244 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019244.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019244.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019244.step2.timeout-reversal.json`
  - **TC-019245** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019245 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019245.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019245.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-019245.step2.split-tender.json`
  - **TC-019246** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019246 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019246.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019246.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019246.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-019246.step3.purchase.json`
  - **TC-019247** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019247 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019247.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019247.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019247.step2.timeout-reversal.json`
  - **TC-019248** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019248 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019248.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019248.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019248.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019248.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019248.step4.timeout-reversal.json`
  - **TC-019249** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019249 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019249.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019249.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019249.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019249.step3.totals.json`
  - **TC-019250** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019250 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019250.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019250.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019250.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019250.step3.totals.json`
  - **TC-019251** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019251 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019251.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019251.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019251.step2.totals.json`
  - **TC-019253** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019253 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019253.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019254** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019254 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019254.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019256** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-019256 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019256.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019115** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019115 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019115.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019116** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019116 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019116.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019118** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019118 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019118.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019119** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019119 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019119.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019120** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019120 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019120.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019122** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019122 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019122.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019123** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019123 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019123.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019127** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019127 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019127.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019128** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019128 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019128.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019129** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019129 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019129.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019130** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019130 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019130.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019131** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019131 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019131.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019133** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019133 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019133.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019134** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019134 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019134.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019135** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019135 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019135.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019135.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019135.step2.reversal.json`
  - **TC-019136** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019136 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019136.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019136.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019136.step2.timeout-reversal.json`
  - **TC-019137** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019137 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019137.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019137.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-019137.step2.void.json`
  - **TC-019138** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019138 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019138.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019138.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019138.step2.timeout-reversal.json`
  - **TC-019139** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019139 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019139.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019139.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-019139.step2.split-tender.json`
  - **TC-019140** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019140 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019140.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019140.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019140.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-019140.step3.purchase.json`
  - **TC-019141** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019141 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019141.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019141.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019141.step2.timeout-reversal.json`
  - **TC-019142** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019142 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019142.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019142.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019142.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019142.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019142.step4.timeout-reversal.json`
  - **TC-019143** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019143 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019143.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019143.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019143.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019143.step3.totals.json`
  - **TC-019144** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019144 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019144.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019144.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019144.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019144.step3.totals.json`
  - **TC-019145** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019145 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019145.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019145.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019145.step2.totals.json`
  - **TC-019148** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019148 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019148.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019150** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019150 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019150.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019151** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019151 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019151.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019152** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019152 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019152.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019153** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019153 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019153.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019154** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019154 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019154.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019155** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe — TC-019155 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019155.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019189** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019189 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019189.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019190** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019190 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019190.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019192** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019192 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019192.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019193** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019193 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019193.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019194** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019194 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019194.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019196** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019196 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019196.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019197** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019197 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019197.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019201** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019201 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019201.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019202** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019202 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019202.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019203** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019203 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019203.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019204** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019204 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019204.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019206** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019206 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019206.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019207** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019207 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019207.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019207.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019207.step2.reversal.json`
  - **TC-019208** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019208 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019208.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019208.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019208.step2.timeout-reversal.json`
  - **TC-019209** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019209 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019209.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019209.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-019209.step2.void.json`
  - **TC-019210** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019210 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019210.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019210.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019210.step2.timeout-reversal.json`
  - **TC-019211** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019211 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019211.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019211.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-019211.step2.split-tender.json`
  - **TC-019212** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019212 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019212.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019212.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019212.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-019212.step3.purchase.json`
  - **TC-019213** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019213 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019213.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019213.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019213.step2.timeout-reversal.json`
  - **TC-019214** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019214 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019214.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019214.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019214.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019214.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019214.step4.timeout-reversal.json`
  - **TC-019215** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019215 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019215.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019215.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-019215.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019215.step3.totals.json`
  - **TC-019216** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019216 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019216.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019216.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-019216.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019216.step3.totals.json`
  - **TC-019217** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019217 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019217.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-019217.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019217.step2.totals.json`
  - **TC-019219** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019219 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019219.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019220** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019220 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019220.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019222** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed — TC-019222 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019222.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019263** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Magnetic Stripe — TC-019263 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019263.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019264** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Magnetic Stripe — TC-019264 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019264.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019265** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Magnetic Stripe — TC-019265 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019265.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019265.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019265.step2.void-return.json`
  - **TC-019266** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Magnetic Stripe — TC-019266 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019266.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019266.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019266.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019266.step3.totals.json`
  - **TC-019267** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Magnetic Stripe — TC-019267 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019267.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019267.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019267.step2.totals.json`
  - **TC-019268** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Magnetic Stripe — TC-019268 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019268.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019275** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Mobile Commerce Device — TC-019275 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019275.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019276** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Mobile Commerce Device — TC-019276 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019276.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019277** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Mobile Commerce Device — TC-019277 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019277.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019277.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019277.step2.void-return.json`
  - **TC-019278** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Mobile Commerce Device — TC-019278 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019278.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019278.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019278.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019278.step3.totals.json`
  - **TC-019279** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Mobile Commerce Device — TC-019279 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019279.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019279.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019279.step2.totals.json`
  - **TC-019280** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Mobile Commerce Device — TC-019280 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019280.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019297** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Mobile Commerce Device — TC-019297 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019297.json` — 3 segments, 20 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 000000000` (deliberate_violation, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 132` (spec_derived, pNone)
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MAGSTRIPE** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019257** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Magnetic Stripe — TC-019257 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019257.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019258** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Magnetic Stripe — TC-019258 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019258.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-019259** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Magnetic Stripe — TC-019259 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019259.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019259.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019259.step2.void-return.json`
  - **TC-019260** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Magnetic Stripe — TC-019260 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019260.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019260.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019260.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019260.step3.totals.json`
  - **TC-019261** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Magnetic Stripe — TC-019261 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019261.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019261.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019261.step2.totals.json`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MANUAL** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-019269** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Manual / Keyed — TC-019269 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019269.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019270** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Manual / Keyed — TC-019270 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019270.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-019271** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Manual / Keyed — TC-019271 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019271.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019271.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019271.step2.void-return.json`
  - **TC-019272** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Manual / Keyed — TC-019272 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019272.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019272.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-019272.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-019272.step3.totals.json`
  - **TC-019273** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Manual / Keyed — TC-019273 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019273.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-019273.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-019273.step2.totals.json`
  - **TC-019274** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Manual / Keyed — TC-019274 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-019274.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_ILLINOIS-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Transactive EBT (Illinois) EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
