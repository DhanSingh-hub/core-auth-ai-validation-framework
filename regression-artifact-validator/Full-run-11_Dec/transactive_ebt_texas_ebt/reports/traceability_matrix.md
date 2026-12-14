# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-ba93fa14f8` · Filter `full-atl105` · Selection `{"network": ["TRANSACTIVE_EBT_TEXAS"], "platform": ["BUYPASS"], "program": ["EBT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T14:36:44.031812+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T14:36:45.884662+00:00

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
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017139 |  | PASS | test_data/TD-TC-017139.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017140 |  | PASS | test_data/TD-TC-017140.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017141 |  | PASS | step 1: test_data/TD-TC-017141.step1.balance-inquiry.json; step 2: test_data/TD-TC-017141.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017142 |  | PASS | test_data/TD-TC-017142.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-017147 |  | PASS | test_data/TD-TC-017147.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-017148 |  | PASS | test_data/TD-TC-017148.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-017149 |  | PASS | step 1: test_data/TD-TC-017149.step1.balance-inquiry.json; step 2: test_data/TD-TC-017149.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-017150 |  | PASS | test_data/TD-TC-017150.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-017135 |  | PASS | test_data/TD-TC-017135.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-017136 |  | PASS | test_data/TD-TC-017136.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-017137 |  | PASS | step 1: test_data/TD-TC-017137.step1.balance-inquiry.json; step 2: test_data/TD-TC-017137.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-017143 |  | PASS | test_data/TD-TC-017143.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-017144 |  | PASS | test_data/TD-TC-017144.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-017145 |  | PASS | step 1: test_data/TD-TC-017145.step1.balance-inquiry.json; step 2: test_data/TD-TC-017145.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-017146 |  | PASS | test_data/TD-TC-017146.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017010 |  | PASS | test_data/TD-TC-017010.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017011 |  | PASS | test_data/TD-TC-017011.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017013 |  | PASS | test_data/TD-TC-017013.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017014 |  | PASS | test_data/TD-TC-017014.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017015 |  | PASS | test_data/TD-TC-017015.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017017 |  | PASS | test_data/TD-TC-017017.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017018 |  | PASS | test_data/TD-TC-017018.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017022 |  | PASS | test_data/TD-TC-017022.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017023 |  | PASS | test_data/TD-TC-017023.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017024 |  | PASS | test_data/TD-TC-017024.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017025 |  | PASS | test_data/TD-TC-017025.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017027 |  | PASS | step 1: test_data/TD-TC-017027.step1.purchase.json; step 2: test_data/TD-TC-017027.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017028 |  | PASS | step 1: test_data/TD-TC-017028.step1.purchase.json; step 2: test_data/TD-TC-017028.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017029 |  | PASS | step 1: test_data/TD-TC-017029.step1.purchase.json; step 2: test_data/TD-TC-017029.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017030 |  | PASS | step 1: test_data/TD-TC-017030.step1.purchase.json; step 2: test_data/TD-TC-017030.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017031 |  | PASS | step 1: test_data/TD-TC-017031.step1.purchase.json; step 2: test_data/TD-TC-017031.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017032 |  | PASS | step 1: test_data/TD-TC-017032.step1.purchase.json; step 2: test_data/TD-TC-017032.step2.timeout-reversal.json; step 3: test_data/TD-TC-017032.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017033 |  | PASS | step 1: test_data/TD-TC-017033.step1.purchase.json; step 2: test_data/TD-TC-017033.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017034 |  | PASS | step 1: test_data/TD-TC-017034.step1.purchase.json; step 2: test_data/TD-TC-017034.step2.timeout-reversal.json; step 3: test_data/TD-TC-017034.step3.timeout-reversal.json; step 4: test_data/TD-TC-017034.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017035 |  | PASS | step 1: test_data/TD-TC-017035.step1.purchase.json; step 2: test_data/TD-TC-017035.step2.reversal.json; step 3: test_data/TD-TC-017035.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017036 |  | PASS | step 1: test_data/TD-TC-017036.step1.purchase.json; step 2: test_data/TD-TC-017036.step2.timeout-reversal.json; step 3: test_data/TD-TC-017036.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017037 |  | PASS | step 1: test_data/TD-TC-017037.step1.purchase.json; step 2: test_data/TD-TC-017037.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017039 |  | PASS | test_data/TD-TC-017039.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017040 |  | PASS | test_data/TD-TC-017040.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017042 |  | PASS | test_data/TD-TC-017042.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017077 |  | PASS | test_data/TD-TC-017077.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017078 |  | PASS | test_data/TD-TC-017078.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017080 |  | PASS | test_data/TD-TC-017080.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017081 |  | PASS | test_data/TD-TC-017081.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017082 |  | PASS | test_data/TD-TC-017082.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017084 |  | PASS | test_data/TD-TC-017084.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017085 |  | PASS | test_data/TD-TC-017085.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017089 |  | PASS | test_data/TD-TC-017089.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017090 |  | PASS | test_data/TD-TC-017090.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017091 |  | PASS | test_data/TD-TC-017091.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017092 |  | PASS | test_data/TD-TC-017092.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017094 |  | PASS | test_data/TD-TC-017094.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017095 |  | PASS | step 1: test_data/TD-TC-017095.step1.purchase.json; step 2: test_data/TD-TC-017095.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017096 |  | PASS | step 1: test_data/TD-TC-017096.step1.purchase.json; step 2: test_data/TD-TC-017096.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017097 |  | PASS | step 1: test_data/TD-TC-017097.step1.purchase.json; step 2: test_data/TD-TC-017097.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017098 |  | PASS | step 1: test_data/TD-TC-017098.step1.purchase.json; step 2: test_data/TD-TC-017098.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017099 |  | PASS | step 1: test_data/TD-TC-017099.step1.purchase.json; step 2: test_data/TD-TC-017099.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017100 |  | PASS | step 1: test_data/TD-TC-017100.step1.purchase.json; step 2: test_data/TD-TC-017100.step2.timeout-reversal.json; step 3: test_data/TD-TC-017100.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017101 |  | PASS | step 1: test_data/TD-TC-017101.step1.purchase.json; step 2: test_data/TD-TC-017101.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017102 |  | PASS | step 1: test_data/TD-TC-017102.step1.purchase.json; step 2: test_data/TD-TC-017102.step2.timeout-reversal.json; step 3: test_data/TD-TC-017102.step3.timeout-reversal.json; step 4: test_data/TD-TC-017102.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017103 |  | PASS | step 1: test_data/TD-TC-017103.step1.purchase.json; step 2: test_data/TD-TC-017103.step2.reversal.json; step 3: test_data/TD-TC-017103.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017104 |  | PASS | step 1: test_data/TD-TC-017104.step1.purchase.json; step 2: test_data/TD-TC-017104.step2.timeout-reversal.json; step 3: test_data/TD-TC-017104.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017105 |  | PASS | step 1: test_data/TD-TC-017105.step1.purchase.json; step 2: test_data/TD-TC-017105.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017107 |  | PASS | test_data/TD-TC-017107.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017108 |  | PASS | test_data/TD-TC-017108.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-017110 |  | PASS | test_data/TD-TC-017110.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016969 |  | PASS | test_data/TD-TC-016969.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016970 |  | PASS | test_data/TD-TC-016970.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016972 |  | PASS | test_data/TD-TC-016972.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016973 |  | PASS | test_data/TD-TC-016973.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016974 |  | PASS | test_data/TD-TC-016974.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016976 |  | PASS | test_data/TD-TC-016976.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016977 |  | PASS | test_data/TD-TC-016977.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016981 |  | PASS | test_data/TD-TC-016981.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016982 |  | PASS | test_data/TD-TC-016982.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016983 |  | PASS | test_data/TD-TC-016983.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016984 |  | PASS | test_data/TD-TC-016984.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016985 |  | PASS | test_data/TD-TC-016985.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016987 |  | PASS | test_data/TD-TC-016987.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016988 |  | PASS | test_data/TD-TC-016988.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016989 |  | PASS | step 1: test_data/TD-TC-016989.step1.purchase.json; step 2: test_data/TD-TC-016989.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016990 |  | PASS | step 1: test_data/TD-TC-016990.step1.purchase.json; step 2: test_data/TD-TC-016990.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016991 |  | PASS | step 1: test_data/TD-TC-016991.step1.purchase.json; step 2: test_data/TD-TC-016991.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016992 |  | PASS | step 1: test_data/TD-TC-016992.step1.purchase.json; step 2: test_data/TD-TC-016992.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016993 |  | PASS | step 1: test_data/TD-TC-016993.step1.purchase.json; step 2: test_data/TD-TC-016993.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016994 |  | PASS | step 1: test_data/TD-TC-016994.step1.purchase.json; step 2: test_data/TD-TC-016994.step2.timeout-reversal.json; step 3: test_data/TD-TC-016994.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016995 |  | PASS | step 1: test_data/TD-TC-016995.step1.purchase.json; step 2: test_data/TD-TC-016995.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016996 |  | PASS | step 1: test_data/TD-TC-016996.step1.purchase.json; step 2: test_data/TD-TC-016996.step2.timeout-reversal.json; step 3: test_data/TD-TC-016996.step3.timeout-reversal.json; step 4: test_data/TD-TC-016996.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016997 |  | PASS | step 1: test_data/TD-TC-016997.step1.purchase.json; step 2: test_data/TD-TC-016997.step2.reversal.json; step 3: test_data/TD-TC-016997.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016998 |  | PASS | step 1: test_data/TD-TC-016998.step1.purchase.json; step 2: test_data/TD-TC-016998.step2.timeout-reversal.json; step 3: test_data/TD-TC-016998.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-016999 |  | PASS | step 1: test_data/TD-TC-016999.step1.purchase.json; step 2: test_data/TD-TC-016999.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017002 |  | PASS | test_data/TD-TC-017002.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017004 |  | PASS | test_data/TD-TC-017004.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017005 |  | PASS | test_data/TD-TC-017005.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017006 |  | PASS | test_data/TD-TC-017006.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017007 |  | PASS | test_data/TD-TC-017007.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017008 |  | PASS | test_data/TD-TC-017008.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-017009 |  | PASS | test_data/TD-TC-017009.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017043 |  | PASS | test_data/TD-TC-017043.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017044 |  | PASS | test_data/TD-TC-017044.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017046 |  | PASS | test_data/TD-TC-017046.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017047 |  | PASS | test_data/TD-TC-017047.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017048 |  | PASS | test_data/TD-TC-017048.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017050 |  | PASS | test_data/TD-TC-017050.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017051 |  | PASS | test_data/TD-TC-017051.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017055 |  | PASS | test_data/TD-TC-017055.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017056 |  | PASS | test_data/TD-TC-017056.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017057 |  | PASS | test_data/TD-TC-017057.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017058 |  | PASS | test_data/TD-TC-017058.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017060 |  | PASS | test_data/TD-TC-017060.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017061 |  | PASS | step 1: test_data/TD-TC-017061.step1.purchase.json; step 2: test_data/TD-TC-017061.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017062 |  | PASS | step 1: test_data/TD-TC-017062.step1.purchase.json; step 2: test_data/TD-TC-017062.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017063 |  | PASS | step 1: test_data/TD-TC-017063.step1.purchase.json; step 2: test_data/TD-TC-017063.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017064 |  | PASS | step 1: test_data/TD-TC-017064.step1.purchase.json; step 2: test_data/TD-TC-017064.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017065 |  | PASS | step 1: test_data/TD-TC-017065.step1.purchase.json; step 2: test_data/TD-TC-017065.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017066 |  | PASS | step 1: test_data/TD-TC-017066.step1.purchase.json; step 2: test_data/TD-TC-017066.step2.timeout-reversal.json; step 3: test_data/TD-TC-017066.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017067 |  | PASS | step 1: test_data/TD-TC-017067.step1.purchase.json; step 2: test_data/TD-TC-017067.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017068 |  | PASS | step 1: test_data/TD-TC-017068.step1.purchase.json; step 2: test_data/TD-TC-017068.step2.timeout-reversal.json; step 3: test_data/TD-TC-017068.step3.timeout-reversal.json; step 4: test_data/TD-TC-017068.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017069 |  | PASS | step 1: test_data/TD-TC-017069.step1.purchase.json; step 2: test_data/TD-TC-017069.step2.reversal.json; step 3: test_data/TD-TC-017069.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017070 |  | PASS | step 1: test_data/TD-TC-017070.step1.purchase.json; step 2: test_data/TD-TC-017070.step2.timeout-reversal.json; step 3: test_data/TD-TC-017070.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017071 |  | PASS | step 1: test_data/TD-TC-017071.step1.purchase.json; step 2: test_data/TD-TC-017071.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017073 |  | PASS | test_data/TD-TC-017073.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017074 |  | PASS | test_data/TD-TC-017074.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL | business_scenario | request | TC-017076 |  | PASS | test_data/TD-TC-017076.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017117 |  | PASS | test_data/TD-TC-017117.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017118 |  | PASS | test_data/TD-TC-017118.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017119 |  | PASS | step 1: test_data/TD-TC-017119.step1.return.json; step 2: test_data/TD-TC-017119.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017120 |  | PASS | step 1: test_data/TD-TC-017120.step1.return.json; step 2: test_data/TD-TC-017120.step2.void-return.json; step 3: test_data/TD-TC-017120.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017121 |  | PASS | step 1: test_data/TD-TC-017121.step1.return.json; step 2: test_data/TD-TC-017121.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-017122 |  | PASS | test_data/TD-TC-017122.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-017129 |  | PASS | test_data/TD-TC-017129.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-017130 |  | PASS | test_data/TD-TC-017130.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-017131 |  | PASS | step 1: test_data/TD-TC-017131.step1.return.json; step 2: test_data/TD-TC-017131.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-017132 |  | PASS | step 1: test_data/TD-TC-017132.step1.return.json; step 2: test_data/TD-TC-017132.step2.void-return.json; step 3: test_data/TD-TC-017132.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-017133 |  | PASS | step 1: test_data/TD-TC-017133.step1.return.json; step 2: test_data/TD-TC-017133.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-017134 |  | PASS | test_data/TD-TC-017134.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-017151 |  | PASS | test_data/TD-TC-017151.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MAGSTRIPE | business_scenario | request | TC-017111 |  | PASS | test_data/TD-TC-017111.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MAGSTRIPE | business_scenario | request | TC-017112 |  | PASS | test_data/TD-TC-017112.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MAGSTRIPE | business_scenario | request | TC-017113 |  | PASS | step 1: test_data/TD-TC-017113.step1.return.json; step 2: test_data/TD-TC-017113.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MAGSTRIPE | business_scenario | request | TC-017114 |  | PASS | step 1: test_data/TD-TC-017114.step1.return.json; step 2: test_data/TD-TC-017114.step2.void-return.json; step 3: test_data/TD-TC-017114.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MAGSTRIPE | business_scenario | request | TC-017115 |  | PASS | step 1: test_data/TD-TC-017115.step1.return.json; step 2: test_data/TD-TC-017115.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MANUAL | business_scenario | request | TC-017123 |  | PASS | test_data/TD-TC-017123.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MANUAL | business_scenario | request | TC-017124 |  | PASS | test_data/TD-TC-017124.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MANUAL | business_scenario | request | TC-017125 |  | PASS | step 1: test_data/TD-TC-017125.step1.return.json; step 2: test_data/TD-TC-017125.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MANUAL | business_scenario | request | TC-017126 |  | PASS | step 1: test_data/TD-TC-017126.step1.return.json; step 2: test_data/TD-TC-017126.step2.void-return.json; step 3: test_data/TD-TC-017126.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MANUAL | business_scenario | request | TC-017127 |  | PASS | step 1: test_data/TD-TC-017127.step1.return.json; step 2: test_data/TD-TC-017127.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MANUAL | business_scenario | request | TC-017128 |  | PASS | test_data/TD-TC-017128.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-5568E038 | BUYPASS ATL105 Transactive EBT (Texas) EBT | TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-5568E038 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Transactive EBT (Texas) EBT
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017139** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Contactless Magnetic Stripe — TC-017139 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017139.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-017140** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Contactless Magnetic Stripe — TC-017140 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017140.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-017141** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Contactless Magnetic Stripe — TC-017141 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017141.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-017141.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-017141.step2.totals.json`
  - **TC-017142** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Contactless Magnetic Stripe — TC-017142 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017142.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017147** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-017147 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017147.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-017148** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-017148 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017148.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-017149** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-017149 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017149.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-017149.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-017149.step2.totals.json`
  - **TC-017150** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Contactless Mobile Commerce Device — TC-017150 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017150.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017135** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Magnetic Stripe — TC-017135 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017135.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-017136** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Magnetic Stripe — TC-017136 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017136.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-017137** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Magnetic Stripe — TC-017137 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017137.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-017137.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-017137.step2.totals.json`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MANUAL** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017143** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Manual / Keyed — TC-017143 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017143.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-017144** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Manual / Keyed — TC-017144 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017144.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E074` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-017145** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Manual / Keyed — TC-017145 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017145.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-017145.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-017145.step2.totals.json`
  - **TC-017146** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Manual / Keyed — TC-017146 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017146.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E073` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MANUAL@MCC_6051** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MANUAL@MCC_6211** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017010** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-017010 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017010.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017011** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-017011 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017011.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017013** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-017013 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017013.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017014** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-017014 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017014.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017015** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-017015 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017015.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017017** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-017017 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017017.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017018** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-017018 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017018.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017022** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-017022 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017022.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017023** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-017023 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017023.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017024** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-017024 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017024.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017025** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-017025 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017025.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017027** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-017027 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017027.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017027.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-017027.step2.reversal.json`
  - **TC-017028** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-017028 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017028.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017028.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017028.step2.timeout-reversal.json`
  - **TC-017029** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-017029 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017029.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017029.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-017029.step2.void.json`
  - **TC-017030** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-017030 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017030.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017030.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017030.step2.timeout-reversal.json`
  - **TC-017031** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-017031 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017031.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017031.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-017031.step2.split-tender.json`
  - **TC-017032** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-017032 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017032.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017032.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017032.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-017032.step3.purchase.json`
  - **TC-017033** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-017033 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017033.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017033.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017033.step2.timeout-reversal.json`
  - **TC-017034** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-017034 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017034.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017034.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017034.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017034.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017034.step4.timeout-reversal.json`
  - **TC-017035** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-017035 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017035.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017035.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-017035.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017035.step3.totals.json`
  - **TC-017036** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-017036 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017036.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017036.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017036.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017036.step3.totals.json`
  - **TC-017037** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-017037 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017037.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017037.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-017037.step2.totals.json`
  - **TC-017039** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-017039 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017039.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017040** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-017040 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017040.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017042** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe — TC-017042 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017042.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017077** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017077 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017077.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017078** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017078 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017078.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017080** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017080 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017080.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017081** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017081 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017081.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017082** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017082 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017082.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017084** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017084 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017084.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017085** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017085 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017085.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017089** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017089 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017089.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017090** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017090 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017090.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017091** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017091 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017091.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017092** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017092 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017092.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017094** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017094 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017094.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017095** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017095 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017095.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017095.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-017095.step2.reversal.json`
  - **TC-017096** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017096 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017096.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017096.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017096.step2.timeout-reversal.json`
  - **TC-017097** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017097 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017097.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017097.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-017097.step2.void.json`
  - **TC-017098** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017098 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017098.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017098.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017098.step2.timeout-reversal.json`
  - **TC-017099** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017099 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017099.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017099.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-017099.step2.split-tender.json`
  - **TC-017100** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017100 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017100.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017100.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017100.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-017100.step3.purchase.json`
  - **TC-017101** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017101 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017101.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017101.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017101.step2.timeout-reversal.json`
  - **TC-017102** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017102 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017102.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017102.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017102.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017102.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017102.step4.timeout-reversal.json`
  - **TC-017103** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017103 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017103.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017103.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-017103.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017103.step3.totals.json`
  - **TC-017104** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017104 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017104.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017104.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017104.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017104.step3.totals.json`
  - **TC-017105** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017105 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017105.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017105.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-017105.step2.totals.json`
  - **TC-017107** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017107 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017107.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017108** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017108 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017108.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017110** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device — TC-017110 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017110.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-016969** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-016969 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016969.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016970** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-016970 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016970.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016972** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-016972 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016972.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016973** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-016973 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016973.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016974** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-016974 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016974.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016976** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-016976 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016976.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016977** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-016977 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016977.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016981** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-016981 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016981.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016982** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-016982 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016982.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016983** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-016983 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016983.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016984** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-016984 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016984.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016985** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-016985 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016985.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016987** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-016987 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016987.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016988** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-016988 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016988.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-016989** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-016989 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016989.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016989.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016989.step2.reversal.json`
  - **TC-016990** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-016990 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016990.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016990.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016990.step2.timeout-reversal.json`
  - **TC-016991** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-016991 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016991.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016991.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-016991.step2.void.json`
  - **TC-016992** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-016992 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016992.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016992.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016992.step2.timeout-reversal.json`
  - **TC-016993** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-016993 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016993.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016993.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-016993.step2.split-tender.json`
  - **TC-016994** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-016994 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016994.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016994.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016994.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-016994.step3.purchase.json`
  - **TC-016995** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-016995 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016995.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016995.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016995.step2.timeout-reversal.json`
  - **TC-016996** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-016996 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016996.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016996.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016996.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016996.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016996.step4.timeout-reversal.json`
  - **TC-016997** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-016997 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016997.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016997.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-016997.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016997.step3.totals.json`
  - **TC-016998** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-016998 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016998.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016998.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-016998.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-016998.step3.totals.json`
  - **TC-016999** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-016999 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-016999.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-016999.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-016999.step2.totals.json`
  - **TC-017002** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-017002 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017002.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017004** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-017004 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017004.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017005** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-017005 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017005.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017006** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-017006 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017006.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017007** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-017007 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017007.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017008** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-017008 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017008.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017009** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe — TC-017009 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017009.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017043** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017043 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017043.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017044** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017044 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017044.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0074` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017046** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017046 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017046.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017047** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017047 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017047.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017048** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017048 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017048.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017050** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017050 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017050.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017051** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017051 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017051.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017055** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017055 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017055.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017056** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017056 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017056.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017057** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017057 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017057.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017058** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017058 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017058.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017060** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017060 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017060.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017061** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017061 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017061.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017061.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-017061.step2.reversal.json`
  - **TC-017062** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017062 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017062.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017062.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017062.step2.timeout-reversal.json`
  - **TC-017063** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017063 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017063.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017063.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-017063.step2.void.json`
  - **TC-017064** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017064 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017064.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017064.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017064.step2.timeout-reversal.json`
  - **TC-017065** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017065 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017065.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017065.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-017065.step2.split-tender.json`
  - **TC-017066** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017066 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017066.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017066.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017066.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-017066.step3.purchase.json`
  - **TC-017067** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017067 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017067.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017067.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017067.step2.timeout-reversal.json`
  - **TC-017068** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017068 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017068.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017068.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017068.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017068.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017068.step4.timeout-reversal.json`
  - **TC-017069** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017069 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017069.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017069.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-017069.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017069.step3.totals.json`
  - **TC-017070** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017070 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017070.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017070.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-017070.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017070.step3.totals.json`
  - **TC-017071** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017071 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017071.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-017071.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-017071.step2.totals.json`
  - **TC-017073** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017073 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017073.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017074** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017074 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017074.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017076** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed — TC-017076 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017076.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017117** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Magnetic Stripe — TC-017117 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017117.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017118** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Magnetic Stripe — TC-017118 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017118.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017119** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Magnetic Stripe — TC-017119 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017119.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-017119.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-017119.step2.void-return.json`
  - **TC-017120** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Magnetic Stripe — TC-017120 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017120.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-017120.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-017120.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017120.step3.totals.json`
  - **TC-017121** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Magnetic Stripe — TC-017121 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017121.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-017121.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-017121.step2.totals.json`
  - **TC-017122** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Magnetic Stripe — TC-017122 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017122.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017129** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Mobile Commerce Device — TC-017129 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017129.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017130** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Mobile Commerce Device — TC-017130 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017130.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017131** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Mobile Commerce Device — TC-017131 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017131.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-017131.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-017131.step2.void-return.json`
  - **TC-017132** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Mobile Commerce Device — TC-017132 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017132.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-017132.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-017132.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017132.step3.totals.json`
  - **TC-017133** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Mobile Commerce Device — TC-017133 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017133.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-017133.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-017133.step2.totals.json`
  - **TC-017134** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Mobile Commerce Device — TC-017134 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017134.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017151** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Mobile Commerce Device — TC-017151 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017151.json` — 3 segments, 20 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 000000000` (deliberate_violation, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 132` (spec_derived, pNone)
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MAGSTRIPE** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017111** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Magnetic Stripe — TC-017111 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017111.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017112** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Magnetic Stripe — TC-017112 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017112.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-017113** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Magnetic Stripe — TC-017113 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017113.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-017113.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-017113.step2.void-return.json`
  - **TC-017114** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Magnetic Stripe — TC-017114 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017114.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-017114.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-017114.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017114.step3.totals.json`
  - **TC-017115** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Magnetic Stripe — TC-017115 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017115.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-017115.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-017115.step2.totals.json`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MANUAL** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-017123** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Manual / Keyed — TC-017123 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017123.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017124** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Manual / Keyed — TC-017124 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017124.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7074` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-017125** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Manual / Keyed — TC-017125 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017125.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-017125.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-017125.step2.void-return.json`
  - **TC-017126** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Manual / Keyed — TC-017126 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017126.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-017126.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-017126.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-017126.step3.totals.json`
  - **TC-017127** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Manual / Keyed — TC-017127 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017127.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-017127.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-017127.step2.totals.json`
  - **TC-017128** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Manual / Keyed — TC-017128 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-017128.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7073` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-EBT-TRANSACTIVE_EBT_TEXAS-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Transactive EBT (Texas) EBT Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
