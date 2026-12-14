# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `pinless-cardtype-fix-2725489cd8` · Filter `pinless-cardtype-fix` · Selection `{"network": ["CONNECTPAY"], "platform": ["BUYPASS"], "program": ["PINLESS_DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-14T11:17:52.931652+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-14T11:17:54.915064+00:00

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
| Total scenarios / test cases | 30 / 50 |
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
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052342 |  | PASS | test_data/TD-TC-052342.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052344 |  | PASS | test_data/TD-TC-052344.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052345 |  | PASS | test_data/TD-TC-052345.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052346 |  | PASS | test_data/TD-TC-052346.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052348 |  | PASS | test_data/TD-TC-052348.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052349 |  | PASS | test_data/TD-TC-052349.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052353 |  | PASS | step 1: test_data/TD-TC-052353.step1.purchase.json; step 2: test_data/TD-TC-052353.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052354 |  | PASS | step 1: test_data/TD-TC-052354.step1.purchase.json; step 2: test_data/TD-TC-052354.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052355 |  | PASS | step 1: test_data/TD-TC-052355.step1.purchase.json; step 2: test_data/TD-TC-052355.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052356 |  | PASS | step 1: test_data/TD-TC-052356.step1.purchase.json; step 2: test_data/TD-TC-052356.step2.timeout-reversal.json; step 3: test_data/TD-TC-052356.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052357 |  | PASS | step 1: test_data/TD-TC-052357.step1.purchase.json; step 2: test_data/TD-TC-052357.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052358 |  | PASS | step 1: test_data/TD-TC-052358.step1.purchase.json; step 2: test_data/TD-TC-052358.step2.timeout-reversal.json; step 3: test_data/TD-TC-052358.step3.timeout-reversal.json; step 4: test_data/TD-TC-052358.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052359 |  | PASS | step 1: test_data/TD-TC-052359.step1.purchase.json; step 2: test_data/TD-TC-052359.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052361 |  | PASS | test_data/TD-TC-052361.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052362 |  | PASS | test_data/TD-TC-052362.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052363 |  | PASS | test_data/TD-TC-052363.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052374 |  | PASS | test_data/TD-TC-052374.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052312 |  | PASS | test_data/TD-TC-052312.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052313 |  | PASS | test_data/TD-TC-052313.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052314 |  | PASS | test_data/TD-TC-052314.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052315 |  | PASS | test_data/TD-TC-052315.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052316 |  | PASS | test_data/TD-TC-052316.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052318 |  | PASS | test_data/TD-TC-052318.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052319 |  | PASS | test_data/TD-TC-052319.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052323 |  | PASS | test_data/TD-TC-052323.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052324 |  | PASS | test_data/TD-TC-052324.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052325 |  | PASS | test_data/TD-TC-052325.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052326 |  | PASS | step 1: test_data/TD-TC-052326.step1.purchase.json; step 2: test_data/TD-TC-052326.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052327 |  | PASS | step 1: test_data/TD-TC-052327.step1.purchase.json; step 2: test_data/TD-TC-052327.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052328 |  | PASS | step 1: test_data/TD-TC-052328.step1.purchase.json; step 2: test_data/TD-TC-052328.step2.split-tender.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052329 |  | PASS | step 1: test_data/TD-TC-052329.step1.purchase.json; step 2: test_data/TD-TC-052329.step2.timeout-reversal.json; step 3: test_data/TD-TC-052329.step3.purchase.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052330 |  | PASS | step 1: test_data/TD-TC-052330.step1.purchase.json; step 2: test_data/TD-TC-052330.step2.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052331 |  | PASS | step 1: test_data/TD-TC-052331.step1.purchase.json; step 2: test_data/TD-TC-052331.step2.timeout-reversal.json; step 3: test_data/TD-TC-052331.step3.timeout-reversal.json; step 4: test_data/TD-TC-052331.step4.timeout-reversal.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052332 |  | PASS | step 1: test_data/TD-TC-052332.step1.purchase.json; step 2: test_data/TD-TC-052332.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052335 |  | PASS | test_data/TD-TC-052335.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052336 |  | PASS | test_data/TD-TC-052336.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052337 |  | PASS | test_data/TD-TC-052337.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052338 |  | PASS | test_data/TD-TC-052338.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052339 |  | PASS | test_data/TD-TC-052339.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052340 |  | PASS | test_data/TD-TC-052340.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052341 |  | PASS | test_data/TD-TC-052341.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052372 |  | PASS | test_data/TD-TC-052372.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-052373 |  | PASS | test_data/TD-TC-052373.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052368 |  | PASS | test_data/TD-TC-052368.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052369 |  | PASS | step 1: test_data/TD-TC-052369.step1.return.json; step 2: test_data/TD-TC-052369.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-052370 |  | PASS | test_data/TD-TC-052370.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE | business_scenario | request | TC-052364 |  | PASS | test_data/TD-TC-052364.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE | business_scenario | request | TC-052365 |  | PASS | step 1: test_data/TD-TC-052365.step1.return.json; step 2: test_data/TD-TC-052365.step2.totals.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE | business_scenario | request | TC-052367 |  | PASS | step 1: test_data/TD-TC-052367.step1.return.json; step 2: test_data/TD-TC-052367.step2.void-return.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE | business_scenario | request | TC-052371 |  | PASS | test_data/TD-TC-052371.json | FULLY_TRACED | pending_review / pending_review / pending_sme |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |
| BR-E3E60A1E | BUYPASS ATL105 ConnectPay PINless POS Debit | TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | pending_review / pending_review / — |

## 5. Requirement detail

### BR-E3E60A1E — FULLY_TRACED · review `pending_review`
> BUYPASS ATL105 ConnectPay PINless POS Debit
Segment `UNMAPPED` · Source page 106 · Derivation `business_requirement`

- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052342** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052342 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052342.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052344** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052344.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052345** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052345 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052345.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052346** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052346 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052346.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052348** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052348 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052348.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052349** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052349 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052349.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052353** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052353 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052353.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052353.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052353.step2.timeout-reversal.json`
  - **TC-052354** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052354 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052354.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052354.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052354.step2.timeout-reversal.json`
  - **TC-052355** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052355 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052355.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052355.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052355.step2.split-tender.json`
  - **TC-052356** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052356.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052356.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052356.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052356.step3.purchase.json`
  - **TC-052357** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052357 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052357.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052357.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052357.step2.timeout-reversal.json`
  - **TC-052358** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052358 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052358.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052358.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052358.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052358.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052358.step4.timeout-reversal.json`
  - **TC-052359** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052359 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052359.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052359.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052359.step2.totals.json`
  - **TC-052361** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052361 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052361.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052362** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052362 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052362.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052363** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052363 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052363.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052374** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe — TC-052374 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052374.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 093` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052312** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052312 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052312.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052313** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052313 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052313.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052314** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052314 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052314.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052315** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052315 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052315.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052316** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052316 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052316.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052318** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052318 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052318.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052319** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052319 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052319.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052323** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052323 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052323.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052324** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052324 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052324.json` — 3 segments, 26 elements (10 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052325** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052325 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052325.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052326** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052326 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052326.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052326.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052326.step2.timeout-reversal.json`
  - **TC-052327** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052327 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052327.step1.purchase.json` — 3 segments, 43 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052327.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052327.step2.timeout-reversal.json`
  - **TC-052328** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052328 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052328.step1.purchase.json` — 3 segments, 46 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052328.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-052328.step2.split-tender.json`
  - **TC-052329** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052329 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052329.step1.purchase.json` — 3 segments, 63 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052329.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052329.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-052329.step3.purchase.json`
  - **TC-052330** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052330 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052330.step1.purchase.json` — 3 segments, 43 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052330.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052330.step2.timeout-reversal.json`
  - **TC-052331** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052331 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052331.step1.purchase.json` — 3 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052331.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052331.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052331.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-052331.step4.timeout-reversal.json`
  - **TC-052332** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052332 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052332.step1.purchase.json` — 4 segments, 41 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-052332.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052332.step2.totals.json`
  - **TC-052335** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052335 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052335.json` — 3 segments, 26 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052336** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052336 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052336.json` — 3 segments, 26 elements (11 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052337** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052337 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052337.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052338** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052338 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052338.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052339** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052339 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052339.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052340** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052340 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052340.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052341** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052341 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052341.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052372** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052372 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052372.json` — 3 segments, 22 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
  - **TC-052373** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe — TC-052373 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052373.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052368** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052368 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052368.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052369** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052369 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052369.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052369.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052369.step2.totals.json`
  - **TC-052370** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Contactless Magnetic Stripe — TC-052370 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052370.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
  - **TC-052364** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052364 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052364.json` — 3 segments, 23 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
  - **TC-052365** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052365 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052365.step1.return.json` — 4 segments, 41 elements (18 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052365.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-052365.step2.totals.json`
  - **TC-052367** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052367 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052367.step1.return.json` — 3 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 083` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-052367.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-052367.step2.void-return.json`
  - **TC-052371** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Magnetic Stripe — TC-052371 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-052371.json` — 3 segments, 23 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0PQMV` (deliberate_violation, pNone); `100.SegmentLength = 084` (spec_derived, pNone)
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`
- **TS-ATL105-PINLESS_DEBIT-CONNECTPAY-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 ConnectPay PINless POS Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `pending_review`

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
