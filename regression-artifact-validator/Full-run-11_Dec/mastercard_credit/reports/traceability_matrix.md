# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-e255b98c91` · Filter `full-atl105` · Selection `{"network": ["MASTERCARD"], "platform": ["BUYPASS"], "program": ["CREDIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T11:55:58.217409+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T11:56:00.870407+00:00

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
| Total scenarios / test cases | 231 / 606 |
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
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001855 |  | PASS | test_data/TD-TC-001855.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001856 |  | PASS | test_data/TD-TC-001856.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001857 |  | PASS | step 1: test_data/TD-TC-001857.step1.auth-only.json; step 2: test_data/TD-TC-001857.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001858 |  | PASS | step 1: test_data/TD-TC-001858.step1.auth-only.json; step 2: test_data/TD-TC-001858.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001859 |  | PASS | step 1: test_data/TD-TC-001859.step1.auth-only.json; step 2: test_data/TD-TC-001859.step2.completion.json; step 3: test_data/TD-TC-001859.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001860 |  | PASS | step 1: test_data/TD-TC-001860.step1.auth-only.json; step 2: test_data/TD-TC-001860.step2.completion.json; step 3: test_data/TD-TC-001860.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001861 |  | PASS | step 1: test_data/TD-TC-001861.step1.auth-only.json; step 2: test_data/TD-TC-001861.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001862 |  | PASS | step 1: test_data/TD-TC-001862.step1.auth-only.json; step 2: test_data/TD-TC-001862.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001863 |  | PASS | step 1: test_data/TD-TC-001863.step1.auth-only.json; step 2: test_data/TD-TC-001863.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001864 |  | PASS | step 1: test_data/TD-TC-001864.step1.auth-only.json; step 2: test_data/TD-TC-001864.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001865 |  | PASS | step 1: test_data/TD-TC-001865.step1.auth-only.json; step 2: test_data/TD-TC-001865.step2.cancellation.json; step 3: test_data/TD-TC-001865.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001866 |  | PASS | step 1: test_data/TD-TC-001866.step1.auth-only.json; step 2: test_data/TD-TC-001866.step2.cancellation.json; step 3: test_data/TD-TC-001866.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001867 |  | PASS | step 1: test_data/TD-TC-001867.step1.auth-only.json; step 2: test_data/TD-TC-001867.step2.completion.json; step 3: test_data/TD-TC-001867.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001868 |  | PASS | step 1: test_data/TD-TC-001868.step1.auth-only.json; step 2: test_data/TD-TC-001868.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001869 |  | PASS | step 1: test_data/TD-TC-001869.step1.auth-only.json; step 2: test_data/TD-TC-001869.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001870 |  | PASS | test_data/TD-TC-001870.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002092 |  | PASS | test_data/TD-TC-002092.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002093 |  | PASS | step 1: test_data/TD-TC-002093.step1.auth-only.json; step 2: test_data/TD-TC-002093.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002094 |  | PASS | step 1: test_data/TD-TC-002094.step1.auth-only.json; step 2: test_data/TD-TC-002094.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002095 |  | PASS | step 1: test_data/TD-TC-002095.step1.auth-only.json; step 2: test_data/TD-TC-002095.step2.completion.json; step 3: test_data/TD-TC-002095.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002096 |  | PASS | step 1: test_data/TD-TC-002096.step1.auth-only.json; step 2: test_data/TD-TC-002096.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002097 |  | PASS | step 1: test_data/TD-TC-002097.step1.auth-only.json; step 2: test_data/TD-TC-002097.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002098 |  | PASS | step 1: test_data/TD-TC-002098.step1.auth-only.json; step 2: test_data/TD-TC-002098.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002099 |  | PASS | step 1: test_data/TD-TC-002099.step1.auth-only.json; step 2: test_data/TD-TC-002099.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002100 |  | PASS | step 1: test_data/TD-TC-002100.step1.auth-only.json; step 2: test_data/TD-TC-002100.step2.cancellation.json; step 3: test_data/TD-TC-002100.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001919 |  | PASS | test_data/TD-TC-001919.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001920 |  | PASS | test_data/TD-TC-001920.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001921 |  | PASS | step 1: test_data/TD-TC-001921.step1.auth-only.json; step 2: test_data/TD-TC-001921.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001922 |  | PASS | step 1: test_data/TD-TC-001922.step1.auth-only.json; step 2: test_data/TD-TC-001922.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001923 |  | PASS | step 1: test_data/TD-TC-001923.step1.auth-only.json; step 2: test_data/TD-TC-001923.step2.completion.json; step 3: test_data/TD-TC-001923.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001924 |  | PASS | step 1: test_data/TD-TC-001924.step1.auth-only.json; step 2: test_data/TD-TC-001924.step2.completion.json; step 3: test_data/TD-TC-001924.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001925 |  | PASS | step 1: test_data/TD-TC-001925.step1.auth-only.json; step 2: test_data/TD-TC-001925.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001926 |  | PASS | step 1: test_data/TD-TC-001926.step1.auth-only.json; step 2: test_data/TD-TC-001926.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001927 |  | PASS | step 1: test_data/TD-TC-001927.step1.auth-only.json; step 2: test_data/TD-TC-001927.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001928 |  | PASS | step 1: test_data/TD-TC-001928.step1.auth-only.json; step 2: test_data/TD-TC-001928.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001929 |  | PASS | step 1: test_data/TD-TC-001929.step1.auth-only.json; step 2: test_data/TD-TC-001929.step2.cancellation.json; step 3: test_data/TD-TC-001929.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001930 |  | PASS | step 1: test_data/TD-TC-001930.step1.auth-only.json; step 2: test_data/TD-TC-001930.step2.cancellation.json; step 3: test_data/TD-TC-001930.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001931 |  | PASS | step 1: test_data/TD-TC-001931.step1.auth-only.json; step 2: test_data/TD-TC-001931.step2.completion.json; step 3: test_data/TD-TC-001931.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001932 |  | PASS | step 1: test_data/TD-TC-001932.step1.auth-only.json; step 2: test_data/TD-TC-001932.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001933 |  | PASS | step 1: test_data/TD-TC-001933.step1.auth-only.json; step 2: test_data/TD-TC-001933.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001934 |  | PASS | test_data/TD-TC-001934.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002101 |  | PASS | test_data/TD-TC-002101.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002102 |  | PASS | step 1: test_data/TD-TC-002102.step1.auth-only.json; step 2: test_data/TD-TC-002102.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002103 |  | PASS | step 1: test_data/TD-TC-002103.step1.auth-only.json; step 2: test_data/TD-TC-002103.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002104 |  | PASS | step 1: test_data/TD-TC-002104.step1.auth-only.json; step 2: test_data/TD-TC-002104.step2.completion.json; step 3: test_data/TD-TC-002104.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002105 |  | PASS | step 1: test_data/TD-TC-002105.step1.auth-only.json; step 2: test_data/TD-TC-002105.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002106 |  | PASS | step 1: test_data/TD-TC-002106.step1.auth-only.json; step 2: test_data/TD-TC-002106.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002107 |  | PASS | step 1: test_data/TD-TC-002107.step1.auth-only.json; step 2: test_data/TD-TC-002107.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002108 |  | PASS | step 1: test_data/TD-TC-002108.step1.auth-only.json; step 2: test_data/TD-TC-002108.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002109 |  | PASS | step 1: test_data/TD-TC-002109.step1.auth-only.json; step 2: test_data/TD-TC-002109.step2.cancellation.json; step 3: test_data/TD-TC-002109.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001903 |  | PASS | test_data/TD-TC-001903.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001904 |  | PASS | test_data/TD-TC-001904.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001905 |  | PASS | step 1: test_data/TD-TC-001905.step1.auth-only.json; step 2: test_data/TD-TC-001905.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001906 |  | PASS | step 1: test_data/TD-TC-001906.step1.auth-only.json; step 2: test_data/TD-TC-001906.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001907 |  | PASS | step 1: test_data/TD-TC-001907.step1.auth-only.json; step 2: test_data/TD-TC-001907.step2.completion.json; step 3: test_data/TD-TC-001907.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001908 |  | PASS | step 1: test_data/TD-TC-001908.step1.auth-only.json; step 2: test_data/TD-TC-001908.step2.completion.json; step 3: test_data/TD-TC-001908.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001909 |  | PASS | step 1: test_data/TD-TC-001909.step1.auth-only.json; step 2: test_data/TD-TC-001909.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001910 |  | PASS | step 1: test_data/TD-TC-001910.step1.auth-only.json; step 2: test_data/TD-TC-001910.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001911 |  | PASS | step 1: test_data/TD-TC-001911.step1.auth-only.json; step 2: test_data/TD-TC-001911.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001912 |  | PASS | step 1: test_data/TD-TC-001912.step1.auth-only.json; step 2: test_data/TD-TC-001912.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001913 |  | PASS | step 1: test_data/TD-TC-001913.step1.auth-only.json; step 2: test_data/TD-TC-001913.step2.cancellation.json; step 3: test_data/TD-TC-001913.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001914 |  | PASS | step 1: test_data/TD-TC-001914.step1.auth-only.json; step 2: test_data/TD-TC-001914.step2.cancellation.json; step 3: test_data/TD-TC-001914.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001915 |  | PASS | step 1: test_data/TD-TC-001915.step1.auth-only.json; step 2: test_data/TD-TC-001915.step2.completion.json; step 3: test_data/TD-TC-001915.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001916 |  | PASS | step 1: test_data/TD-TC-001916.step1.auth-only.json; step 2: test_data/TD-TC-001916.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001917 |  | PASS | step 1: test_data/TD-TC-001917.step1.auth-only.json; step 2: test_data/TD-TC-001917.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001918 |  | PASS | test_data/TD-TC-001918.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001801 |  | PASS | test_data/TD-TC-001801.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001802 |  | PASS | test_data/TD-TC-001802.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001803 |  | PASS | step 1: test_data/TD-TC-001803.step1.auth-only.json; step 2: test_data/TD-TC-001803.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001804 |  | PASS | step 1: test_data/TD-TC-001804.step1.auth-only.json; step 2: test_data/TD-TC-001804.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001805 |  | PASS | step 1: test_data/TD-TC-001805.step1.auth-only.json; step 2: test_data/TD-TC-001805.step2.completion.json; step 3: test_data/TD-TC-001805.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001806 |  | PASS | step 1: test_data/TD-TC-001806.step1.auth-only.json; step 2: test_data/TD-TC-001806.step2.completion.json; step 3: test_data/TD-TC-001806.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001807 |  | PASS | step 1: test_data/TD-TC-001807.step1.auth-only.json; step 2: test_data/TD-TC-001807.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001808 |  | PASS | step 1: test_data/TD-TC-001808.step1.auth-only.json; step 2: test_data/TD-TC-001808.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001809 |  | PASS | step 1: test_data/TD-TC-001809.step1.auth-only.json; step 2: test_data/TD-TC-001809.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001810 |  | PASS | step 1: test_data/TD-TC-001810.step1.auth-only.json; step 2: test_data/TD-TC-001810.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001811 |  | PASS | step 1: test_data/TD-TC-001811.step1.auth-only.json; step 2: test_data/TD-TC-001811.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001812 |  | PASS | step 1: test_data/TD-TC-001812.step1.auth-only.json; step 2: test_data/TD-TC-001812.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001813 |  | PASS | step 1: test_data/TD-TC-001813.step1.auth-only.json; step 2: test_data/TD-TC-001813.step2.cancellation.json; step 3: test_data/TD-TC-001813.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001814 |  | PASS | step 1: test_data/TD-TC-001814.step1.auth-only.json; step 2: test_data/TD-TC-001814.step2.cancellation.json; step 3: test_data/TD-TC-001814.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001815 |  | PASS | step 1: test_data/TD-TC-001815.step1.auth-only.json; step 2: test_data/TD-TC-001815.step2.completion.json; step 3: test_data/TD-TC-001815.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001816 |  | PASS | step 1: test_data/TD-TC-001816.step1.auth-only.json; step 2: test_data/TD-TC-001816.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001817 |  | PASS | test_data/TD-TC-001817.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001818 |  | PASS | step 1: test_data/TD-TC-001818.step1.auth-only.json; step 2: test_data/TD-TC-001818.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001819 |  | PASS | test_data/TD-TC-001819.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002061 |  | PASS | test_data/TD-TC-002061.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002062 |  | PASS | step 1: test_data/TD-TC-002062.step1.auth-only.json; step 2: test_data/TD-TC-002062.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002063 |  | PASS | step 1: test_data/TD-TC-002063.step1.auth-only.json; step 2: test_data/TD-TC-002063.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002064 |  | PASS | step 1: test_data/TD-TC-002064.step1.auth-only.json; step 2: test_data/TD-TC-002064.step2.completion.json; step 3: test_data/TD-TC-002064.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002065 |  | PASS | step 1: test_data/TD-TC-002065.step1.auth-only.json; step 2: test_data/TD-TC-002065.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002066 |  | PASS | step 1: test_data/TD-TC-002066.step1.auth-only.json; step 2: test_data/TD-TC-002066.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002067 |  | PASS | step 1: test_data/TD-TC-002067.step1.auth-only.json; step 2: test_data/TD-TC-002067.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002068 |  | PASS | step 1: test_data/TD-TC-002068.step1.auth-only.json; step 2: test_data/TD-TC-002068.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002069 |  | PASS | step 1: test_data/TD-TC-002069.step1.auth-only.json; step 2: test_data/TD-TC-002069.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002070 |  | PASS | step 1: test_data/TD-TC-002070.step1.auth-only.json; step 2: test_data/TD-TC-002070.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002071 |  | PASS | step 1: test_data/TD-TC-002071.step1.auth-only.json; step 2: test_data/TD-TC-002071.step2.cancellation.json; step 3: test_data/TD-TC-002071.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001820 |  | PASS | test_data/TD-TC-001820.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001821 |  | PASS | test_data/TD-TC-001821.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001822 |  | PASS | step 1: test_data/TD-TC-001822.step1.auth-only.json; step 2: test_data/TD-TC-001822.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001823 |  | PASS | step 1: test_data/TD-TC-001823.step1.auth-only.json; step 2: test_data/TD-TC-001823.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001824 |  | PASS | step 1: test_data/TD-TC-001824.step1.auth-only.json; step 2: test_data/TD-TC-001824.step2.completion.json; step 3: test_data/TD-TC-001824.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001825 |  | PASS | step 1: test_data/TD-TC-001825.step1.auth-only.json; step 2: test_data/TD-TC-001825.step2.completion.json; step 3: test_data/TD-TC-001825.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001826 |  | PASS | step 1: test_data/TD-TC-001826.step1.auth-only.json; step 2: test_data/TD-TC-001826.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001827 |  | PASS | step 1: test_data/TD-TC-001827.step1.auth-only.json; step 2: test_data/TD-TC-001827.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001828 |  | PASS | step 1: test_data/TD-TC-001828.step1.auth-only.json; step 2: test_data/TD-TC-001828.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001829 |  | PASS | step 1: test_data/TD-TC-001829.step1.auth-only.json; step 2: test_data/TD-TC-001829.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001830 |  | PASS | step 1: test_data/TD-TC-001830.step1.auth-only.json; step 2: test_data/TD-TC-001830.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001831 |  | PASS | step 1: test_data/TD-TC-001831.step1.auth-only.json; step 2: test_data/TD-TC-001831.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001832 |  | PASS | step 1: test_data/TD-TC-001832.step1.auth-only.json; step 2: test_data/TD-TC-001832.step2.cancellation.json; step 3: test_data/TD-TC-001832.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001833 |  | PASS | step 1: test_data/TD-TC-001833.step1.auth-only.json; step 2: test_data/TD-TC-001833.step2.cancellation.json; step 3: test_data/TD-TC-001833.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001834 |  | PASS | step 1: test_data/TD-TC-001834.step1.auth-only.json; step 2: test_data/TD-TC-001834.step2.completion.json; step 3: test_data/TD-TC-001834.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001835 |  | PASS | step 1: test_data/TD-TC-001835.step1.auth-only.json; step 2: test_data/TD-TC-001835.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001836 |  | PASS | test_data/TD-TC-001836.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001837 |  | PASS | step 1: test_data/TD-TC-001837.step1.auth-only.json; step 2: test_data/TD-TC-001837.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001838 |  | PASS | test_data/TD-TC-001838.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-002112 |  | PASS | test_data/TD-TC-002112.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-002118 |  | PASS | test_data/TD-TC-002118.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002072 |  | PASS | test_data/TD-TC-002072.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002073 |  | PASS | step 1: test_data/TD-TC-002073.step1.auth-only.json; step 2: test_data/TD-TC-002073.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002074 |  | PASS | step 1: test_data/TD-TC-002074.step1.auth-only.json; step 2: test_data/TD-TC-002074.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002075 |  | PASS | step 1: test_data/TD-TC-002075.step1.auth-only.json; step 2: test_data/TD-TC-002075.step2.completion.json; step 3: test_data/TD-TC-002075.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002076 |  | PASS | step 1: test_data/TD-TC-002076.step1.auth-only.json; step 2: test_data/TD-TC-002076.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002077 |  | PASS | step 1: test_data/TD-TC-002077.step1.auth-only.json; step 2: test_data/TD-TC-002077.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002078 |  | PASS | step 1: test_data/TD-TC-002078.step1.auth-only.json; step 2: test_data/TD-TC-002078.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002079 |  | PASS | step 1: test_data/TD-TC-002079.step1.auth-only.json; step 2: test_data/TD-TC-002079.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002080 |  | PASS | step 1: test_data/TD-TC-002080.step1.auth-only.json; step 2: test_data/TD-TC-002080.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002081 |  | PASS | step 1: test_data/TD-TC-002081.step1.auth-only.json; step 2: test_data/TD-TC-002081.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002082 |  | PASS | step 1: test_data/TD-TC-002082.step1.auth-only.json; step 2: test_data/TD-TC-002082.step2.cancellation.json; step 3: test_data/TD-TC-002082.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001887 |  | PASS | test_data/TD-TC-001887.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001888 |  | PASS | test_data/TD-TC-001888.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001889 |  | PASS | step 1: test_data/TD-TC-001889.step1.auth-only.json; step 2: test_data/TD-TC-001889.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001890 |  | PASS | step 1: test_data/TD-TC-001890.step1.auth-only.json; step 2: test_data/TD-TC-001890.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001891 |  | PASS | step 1: test_data/TD-TC-001891.step1.auth-only.json; step 2: test_data/TD-TC-001891.step2.completion.json; step 3: test_data/TD-TC-001891.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001892 |  | PASS | step 1: test_data/TD-TC-001892.step1.auth-only.json; step 2: test_data/TD-TC-001892.step2.completion.json; step 3: test_data/TD-TC-001892.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001893 |  | PASS | step 1: test_data/TD-TC-001893.step1.auth-only.json; step 2: test_data/TD-TC-001893.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001894 |  | PASS | step 1: test_data/TD-TC-001894.step1.auth-only.json; step 2: test_data/TD-TC-001894.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001895 |  | PASS | step 1: test_data/TD-TC-001895.step1.auth-only.json; step 2: test_data/TD-TC-001895.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001896 |  | PASS | step 1: test_data/TD-TC-001896.step1.auth-only.json; step 2: test_data/TD-TC-001896.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001897 |  | PASS | step 1: test_data/TD-TC-001897.step1.auth-only.json; step 2: test_data/TD-TC-001897.step2.cancellation.json; step 3: test_data/TD-TC-001897.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001898 |  | PASS | step 1: test_data/TD-TC-001898.step1.auth-only.json; step 2: test_data/TD-TC-001898.step2.cancellation.json; step 3: test_data/TD-TC-001898.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001899 |  | PASS | step 1: test_data/TD-TC-001899.step1.auth-only.json; step 2: test_data/TD-TC-001899.step2.completion.json; step 3: test_data/TD-TC-001899.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001900 |  | PASS | step 1: test_data/TD-TC-001900.step1.auth-only.json; step 2: test_data/TD-TC-001900.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001901 |  | PASS | step 1: test_data/TD-TC-001901.step1.auth-only.json; step 2: test_data/TD-TC-001901.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001902 |  | PASS | test_data/TD-TC-001902.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001839 |  | PASS | test_data/TD-TC-001839.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001840 |  | PASS | test_data/TD-TC-001840.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001841 |  | PASS | step 1: test_data/TD-TC-001841.step1.auth-only.json; step 2: test_data/TD-TC-001841.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001842 |  | PASS | step 1: test_data/TD-TC-001842.step1.auth-only.json; step 2: test_data/TD-TC-001842.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001843 |  | PASS | step 1: test_data/TD-TC-001843.step1.auth-only.json; step 2: test_data/TD-TC-001843.step2.completion.json; step 3: test_data/TD-TC-001843.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001844 |  | PASS | step 1: test_data/TD-TC-001844.step1.auth-only.json; step 2: test_data/TD-TC-001844.step2.completion.json; step 3: test_data/TD-TC-001844.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001845 |  | PASS | step 1: test_data/TD-TC-001845.step1.auth-only.json; step 2: test_data/TD-TC-001845.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001846 |  | PASS | step 1: test_data/TD-TC-001846.step1.auth-only.json; step 2: test_data/TD-TC-001846.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001847 |  | PASS | step 1: test_data/TD-TC-001847.step1.auth-only.json; step 2: test_data/TD-TC-001847.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001848 |  | PASS | step 1: test_data/TD-TC-001848.step1.auth-only.json; step 2: test_data/TD-TC-001848.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001849 |  | PASS | step 1: test_data/TD-TC-001849.step1.auth-only.json; step 2: test_data/TD-TC-001849.step2.cancellation.json; step 3: test_data/TD-TC-001849.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001850 |  | PASS | step 1: test_data/TD-TC-001850.step1.auth-only.json; step 2: test_data/TD-TC-001850.step2.cancellation.json; step 3: test_data/TD-TC-001850.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001851 |  | PASS | step 1: test_data/TD-TC-001851.step1.auth-only.json; step 2: test_data/TD-TC-001851.step2.completion.json; step 3: test_data/TD-TC-001851.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001852 |  | PASS | step 1: test_data/TD-TC-001852.step1.auth-only.json; step 2: test_data/TD-TC-001852.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001853 |  | PASS | step 1: test_data/TD-TC-001853.step1.auth-only.json; step 2: test_data/TD-TC-001853.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001854 |  | PASS | test_data/TD-TC-001854.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002083 |  | PASS | test_data/TD-TC-002083.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002084 |  | PASS | step 1: test_data/TD-TC-002084.step1.auth-only.json; step 2: test_data/TD-TC-002084.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002085 |  | PASS | step 1: test_data/TD-TC-002085.step1.auth-only.json; step 2: test_data/TD-TC-002085.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002086 |  | PASS | step 1: test_data/TD-TC-002086.step1.auth-only.json; step 2: test_data/TD-TC-002086.step2.completion.json; step 3: test_data/TD-TC-002086.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002087 |  | PASS | step 1: test_data/TD-TC-002087.step1.auth-only.json; step 2: test_data/TD-TC-002087.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002088 |  | PASS | step 1: test_data/TD-TC-002088.step1.auth-only.json; step 2: test_data/TD-TC-002088.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002089 |  | PASS | step 1: test_data/TD-TC-002089.step1.auth-only.json; step 2: test_data/TD-TC-002089.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002090 |  | PASS | step 1: test_data/TD-TC-002090.step1.auth-only.json; step 2: test_data/TD-TC-002090.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002091 |  | PASS | step 1: test_data/TD-TC-002091.step1.auth-only.json; step 2: test_data/TD-TC-002091.step2.cancellation.json; step 3: test_data/TD-TC-002091.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-001871 |  | PASS | test_data/TD-TC-001871.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-001872 |  | PASS | test_data/TD-TC-001872.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-001873 |  | PASS | step 1: test_data/TD-TC-001873.step1.auth-only.json; step 2: test_data/TD-TC-001873.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-001874 |  | PASS | step 1: test_data/TD-TC-001874.step1.auth-only.json; step 2: test_data/TD-TC-001874.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-001875 |  | PASS | step 1: test_data/TD-TC-001875.step1.auth-only.json; step 2: test_data/TD-TC-001875.step2.completion.json; step 3: test_data/TD-TC-001875.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-001876 |  | PASS | step 1: test_data/TD-TC-001876.step1.auth-only.json; step 2: test_data/TD-TC-001876.step2.completion.json; step 3: test_data/TD-TC-001876.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-001877 |  | PASS | step 1: test_data/TD-TC-001877.step1.auth-only.json; step 2: test_data/TD-TC-001877.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-001878 |  | PASS | step 1: test_data/TD-TC-001878.step1.auth-only.json; step 2: test_data/TD-TC-001878.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-001879 |  | PASS | step 1: test_data/TD-TC-001879.step1.auth-only.json; step 2: test_data/TD-TC-001879.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-001880 |  | PASS | step 1: test_data/TD-TC-001880.step1.auth-only.json; step 2: test_data/TD-TC-001880.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-001881 |  | PASS | step 1: test_data/TD-TC-001881.step1.auth-only.json; step 2: test_data/TD-TC-001881.step2.cancellation.json; step 3: test_data/TD-TC-001881.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-001882 |  | PASS | step 1: test_data/TD-TC-001882.step1.auth-only.json; step 2: test_data/TD-TC-001882.step2.cancellation.json; step 3: test_data/TD-TC-001882.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-001883 |  | PASS | step 1: test_data/TD-TC-001883.step1.auth-only.json; step 2: test_data/TD-TC-001883.step2.completion.json; step 3: test_data/TD-TC-001883.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-001884 |  | PASS | step 1: test_data/TD-TC-001884.step1.auth-only.json; step 2: test_data/TD-TC-001884.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-001885 |  | PASS | step 1: test_data/TD-TC-001885.step1.auth-only.json; step 2: test_data/TD-TC-001885.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-001886 |  | PASS | test_data/TD-TC-001886.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002016 |  | PASS | test_data/TD-TC-002016.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002017 |  | PASS | step 1: test_data/TD-TC-002017.step1.balance-inquiry.json; step 2: test_data/TD-TC-002017.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002018 |  | PASS | test_data/TD-TC-002018.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-002028 |  | PASS | test_data/TD-TC-002028.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-002029 |  | PASS | step 1: test_data/TD-TC-002029.step1.balance-inquiry.json; step 2: test_data/TD-TC-002029.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-002030 |  | PASS | test_data/TD-TC-002030.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CREDENTIAL_ON_FILE | business_scenario | request | TC-002025 |  | PASS | test_data/TD-TC-002025.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CREDENTIAL_ON_FILE | business_scenario | request | TC-002026 |  | PASS | step 1: test_data/TD-TC-002026.step1.balance-inquiry.json; step 2: test_data/TD-TC-002026.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CREDENTIAL_ON_FILE | business_scenario | request | TC-002027 |  | PASS | test_data/TD-TC-002027.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-002005 |  | PASS | test_data/TD-TC-002005.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-002006 |  | PASS | step 1: test_data/TD-TC-002006.step1.balance-inquiry.json; step 2: test_data/TD-TC-002006.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-002007 |  | PASS | test_data/TD-TC-002007.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-002008 |  | PASS | test_data/TD-TC-002008.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-002009 |  | PASS | test_data/TD-TC-002009.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-002010 |  | PASS | step 1: test_data/TD-TC-002010.step1.balance-inquiry.json; step 2: test_data/TD-TC-002010.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-002011 |  | PASS | test_data/TD-TC-002011.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-002012 |  | PASS | test_data/TD-TC-002012.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-002117 |  | PASS | test_data/TD-TC-002117.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-002022 |  | PASS | test_data/TD-TC-002022.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-002023 |  | PASS | step 1: test_data/TD-TC-002023.step1.balance-inquiry.json; step 2: test_data/TD-TC-002023.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-002024 |  | PASS | test_data/TD-TC-002024.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-002013 |  | PASS | test_data/TD-TC-002013.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-002014 |  | PASS | step 1: test_data/TD-TC-002014.step1.balance-inquiry.json; step 2: test_data/TD-TC-002014.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-002015 |  | PASS | test_data/TD-TC-002015.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-002019 |  | PASS | test_data/TD-TC-002019.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-002020 |  | PASS | step 1: test_data/TD-TC-002020.step1.balance-inquiry.json; step 2: test_data/TD-TC-002020.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-002021 |  | PASS | test_data/TD-TC-002021.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001952 |  | PASS | test_data/TD-TC-001952.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001953 |  | PASS | test_data/TD-TC-001953.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001954 |  | PASS | step 1: test_data/TD-TC-001954.step1.moto-auth-only.json; step 2: test_data/TD-TC-001954.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001955 |  | PASS | step 1: test_data/TD-TC-001955.step1.moto-auth-only.json; step 2: test_data/TD-TC-001955.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001956 |  | PASS | step 1: test_data/TD-TC-001956.step1.moto-auth-only.json; step 2: test_data/TD-TC-001956.step2.cancellation.json; step 3: test_data/TD-TC-001956.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001957 |  | PASS | step 1: test_data/TD-TC-001957.step1.moto-auth-only.json; step 2: test_data/TD-TC-001957.step2.cancellation.json; step 3: test_data/TD-TC-001957.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001958 |  | PASS | step 1: test_data/TD-TC-001958.step1.moto-auth-only.json; step 2: test_data/TD-TC-001958.step2.completion.json; step 3: test_data/TD-TC-001958.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001959 |  | PASS | step 1: test_data/TD-TC-001959.step1.moto-auth-only.json; step 2: test_data/TD-TC-001959.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001960 |  | PASS | step 1: test_data/TD-TC-001960.step1.moto-auth-only.json; step 2: test_data/TD-TC-001960.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001961 |  | PASS | test_data/TD-TC-001961.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001962 |  | PASS | test_data/TD-TC-001962.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001935 |  | PASS | test_data/TD-TC-001935.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001936 |  | PASS | test_data/TD-TC-001936.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001937 |  | PASS | step 1: test_data/TD-TC-001937.step1.moto-auth-only.json; step 2: test_data/TD-TC-001937.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001938 |  | PASS | step 1: test_data/TD-TC-001938.step1.moto-auth-only.json; step 2: test_data/TD-TC-001938.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001939 |  | PASS | step 1: test_data/TD-TC-001939.step1.moto-auth-only.json; step 2: test_data/TD-TC-001939.step2.cancellation.json; step 3: test_data/TD-TC-001939.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001940 |  | PASS | step 1: test_data/TD-TC-001940.step1.moto-auth-only.json; step 2: test_data/TD-TC-001940.step2.cancellation.json; step 3: test_data/TD-TC-001940.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001941 |  | PASS | step 1: test_data/TD-TC-001941.step1.moto-auth-only.json; step 2: test_data/TD-TC-001941.step2.completion.json; step 3: test_data/TD-TC-001941.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001942 |  | PASS | step 1: test_data/TD-TC-001942.step1.moto-auth-only.json; step 2: test_data/TD-TC-001942.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001943 |  | PASS | step 1: test_data/TD-TC-001943.step1.moto-auth-only.json; step 2: test_data/TD-TC-001943.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001944 |  | PASS | test_data/TD-TC-001944.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001945 |  | PASS | test_data/TD-TC-001945.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001946 |  | PASS | test_data/TD-TC-001946.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001947 |  | PASS | test_data/TD-TC-001947.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001948 |  | PASS | test_data/TD-TC-001948.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001949 |  | PASS | test_data/TD-TC-001949.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001950 |  | PASS | test_data/TD-TC-001950.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001951 |  | PASS | test_data/TD-TC-001951.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001791 |  | PASS | test_data/TD-TC-001791.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001792 |  | PASS | step 1: test_data/TD-TC-001792.step1.moto-purchase.json; step 2: test_data/TD-TC-001792.step2.moto-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001793 |  | PASS | step 1: test_data/TD-TC-001793.step1.moto-purchase.json; step 2: test_data/TD-TC-001793.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001794 |  | PASS | step 1: test_data/TD-TC-001794.step1.moto-purchase.json; step 2: test_data/TD-TC-001794.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001795 |  | PASS | step 1: test_data/TD-TC-001795.step1.moto-purchase.json; step 2: test_data/TD-TC-001795.step2.timeout-reversal.json; step 3: test_data/TD-TC-001795.step3.moto-purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001796 |  | PASS | step 1: test_data/TD-TC-001796.step1.moto-purchase.json; step 2: test_data/TD-TC-001796.step2.moto-reversal.json; step 3: test_data/TD-TC-001796.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001797 |  | PASS | step 1: test_data/TD-TC-001797.step1.moto-purchase.json; step 2: test_data/TD-TC-001797.step2.timeout-reversal.json; step 3: test_data/TD-TC-001797.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001798 |  | PASS | step 1: test_data/TD-TC-001798.step1.moto-purchase.json; step 2: test_data/TD-TC-001798.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001799 |  | PASS | test_data/TD-TC-001799.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001800 |  | PASS | test_data/TD-TC-001800.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-001781 |  | PASS | test_data/TD-TC-001781.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-001782 |  | PASS | step 1: test_data/TD-TC-001782.step1.moto-purchase.json; step 2: test_data/TD-TC-001782.step2.moto-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-001783 |  | PASS | step 1: test_data/TD-TC-001783.step1.moto-purchase.json; step 2: test_data/TD-TC-001783.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-001784 |  | PASS | step 1: test_data/TD-TC-001784.step1.moto-purchase.json; step 2: test_data/TD-TC-001784.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-001785 |  | PASS | step 1: test_data/TD-TC-001785.step1.moto-purchase.json; step 2: test_data/TD-TC-001785.step2.timeout-reversal.json; step 3: test_data/TD-TC-001785.step3.moto-purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-001786 |  | PASS | step 1: test_data/TD-TC-001786.step1.moto-purchase.json; step 2: test_data/TD-TC-001786.step2.moto-reversal.json; step 3: test_data/TD-TC-001786.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-001787 |  | PASS | step 1: test_data/TD-TC-001787.step1.moto-purchase.json; step 2: test_data/TD-TC-001787.step2.timeout-reversal.json; step 3: test_data/TD-TC-001787.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-001788 |  | PASS | step 1: test_data/TD-TC-001788.step1.moto-purchase.json; step 2: test_data/TD-TC-001788.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-001789 |  | PASS | test_data/TD-TC-001789.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-001790 |  | PASS | test_data/TD-TC-001790.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001570 |  | PASS | test_data/TD-TC-001570.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001572 |  | PASS | test_data/TD-TC-001572.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001573 |  | PASS | test_data/TD-TC-001573.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001574 |  | PASS | test_data/TD-TC-001574.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001575 |  | PASS | test_data/TD-TC-001575.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001577 |  | PASS | test_data/TD-TC-001577.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001578 |  | PASS | test_data/TD-TC-001578.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001579 |  | PASS | test_data/TD-TC-001579.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001580 |  | PASS | test_data/TD-TC-001580.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001586 |  | PASS | test_data/TD-TC-001586.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001587 |  | PASS | test_data/TD-TC-001587.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001588 |  | PASS | test_data/TD-TC-001588.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001589 |  | PASS | test_data/TD-TC-001589.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001590 |  | REJECT | test_data/TD-TC-001590.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001591 |  | REJECT | test_data/TD-TC-001591.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001592 |  | PASS | test_data/TD-TC-001592.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001593 |  | PASS | step 1: test_data/TD-TC-001593.step1.purchase.json; step 2: test_data/TD-TC-001593.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001594 |  | PASS | step 1: test_data/TD-TC-001594.step1.purchase.json; step 2: test_data/TD-TC-001594.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001595 |  | PASS | step 1: test_data/TD-TC-001595.step1.purchase.json; step 2: test_data/TD-TC-001595.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001596 |  | PASS | step 1: test_data/TD-TC-001596.step1.purchase.json; step 2: test_data/TD-TC-001596.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001597 |  | PASS | step 1: test_data/TD-TC-001597.step1.purchase.json; step 2: test_data/TD-TC-001597.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001598 |  | PASS | step 1: test_data/TD-TC-001598.step1.purchase.json; step 2: test_data/TD-TC-001598.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001599 |  | PASS | step 1: test_data/TD-TC-001599.step1.purchase.json; step 2: test_data/TD-TC-001599.step2.timeout-reversal.json; step 3: test_data/TD-TC-001599.step3.timeout-reversal.json; step 4: test_data/TD-TC-001599.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001600 |  | PASS | step 1: test_data/TD-TC-001600.step1.purchase.json; step 2: test_data/TD-TC-001600.step2.reversal.json; step 3: test_data/TD-TC-001600.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001601 |  | PASS | step 1: test_data/TD-TC-001601.step1.purchase.json; step 2: test_data/TD-TC-001601.step2.timeout-reversal.json; step 3: test_data/TD-TC-001601.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001602 |  | PASS | step 1: test_data/TD-TC-001602.step1.purchase.json; step 2: test_data/TD-TC-001602.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001605 |  | PASS | test_data/TD-TC-001605.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001606 |  | PASS | test_data/TD-TC-001606.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001607 |  | PASS | test_data/TD-TC-001607.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002049 |  | PASS | test_data/TD-TC-002049.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002051 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002052 |  | PASS | step 1: test_data/TD-TC-002052.step1.purchase.json; step 2: test_data/TD-TC-002052.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002054 |  | PASS | test_data/TD-TC-002054.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001739 |  | PASS | test_data/TD-TC-001739.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001741 |  | PASS | test_data/TD-TC-001741.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001742 |  | PASS | test_data/TD-TC-001742.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001743 |  | PASS | test_data/TD-TC-001743.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001744 |  | PASS | test_data/TD-TC-001744.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001746 |  | PASS | test_data/TD-TC-001746.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001747 |  | PASS | test_data/TD-TC-001747.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001748 |  | PASS | test_data/TD-TC-001748.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001749 |  | PASS | test_data/TD-TC-001749.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001755 |  | PASS | test_data/TD-TC-001755.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001756 |  | PASS | test_data/TD-TC-001756.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001757 |  | PASS | test_data/TD-TC-001757.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001758 |  | PASS | test_data/TD-TC-001758.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001759 |  | REJECT | test_data/TD-TC-001759.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001760 |  | REJECT | test_data/TD-TC-001760.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001761 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001762 |  | PASS | test_data/TD-TC-001762.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001763 |  | PASS | step 1: test_data/TD-TC-001763.step1.purchase.json; step 2: test_data/TD-TC-001763.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001764 |  | PASS | step 1: test_data/TD-TC-001764.step1.purchase.json; step 2: test_data/TD-TC-001764.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001765 |  | PASS | step 1: test_data/TD-TC-001765.step1.purchase.json; step 2: test_data/TD-TC-001765.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001766 |  | PASS | step 1: test_data/TD-TC-001766.step1.purchase.json; step 2: test_data/TD-TC-001766.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001767 |  | PASS | step 1: test_data/TD-TC-001767.step1.purchase.json; step 2: test_data/TD-TC-001767.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001768 |  | PASS | step 1: test_data/TD-TC-001768.step1.purchase.json; step 2: test_data/TD-TC-001768.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001769 |  | PASS | step 1: test_data/TD-TC-001769.step1.purchase.json; step 2: test_data/TD-TC-001769.step2.timeout-reversal.json; step 3: test_data/TD-TC-001769.step3.timeout-reversal.json; step 4: test_data/TD-TC-001769.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001770 |  | PASS | step 1: test_data/TD-TC-001770.step1.purchase.json; step 2: test_data/TD-TC-001770.step2.reversal.json; step 3: test_data/TD-TC-001770.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001771 |  | PASS | step 1: test_data/TD-TC-001771.step1.purchase.json; step 2: test_data/TD-TC-001771.step2.timeout-reversal.json; step 3: test_data/TD-TC-001771.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001772 |  | PASS | step 1: test_data/TD-TC-001772.step1.purchase.json; step 2: test_data/TD-TC-001772.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001775 |  | PASS | test_data/TD-TC-001775.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001776 |  | PASS | test_data/TD-TC-001776.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001777 |  | PASS | test_data/TD-TC-001777.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002055 |  | PASS | test_data/TD-TC-002055.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002057 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002058 |  | PASS | step 1: test_data/TD-TC-002058.step1.purchase.json; step 2: test_data/TD-TC-002058.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002060 |  | PASS | test_data/TD-TC-002060.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001693 |  | PASS | step 1: test_data/TD-TC-001693.step1.purchase.json; step 2: test_data/TD-TC-001693.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001694 |  | PASS | test_data/TD-TC-001694.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001696 |  | PASS | test_data/TD-TC-001696.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001697 |  | PASS | test_data/TD-TC-001697.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001698 |  | PASS | test_data/TD-TC-001698.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001699 |  | PASS | test_data/TD-TC-001699.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001701 |  | PASS | test_data/TD-TC-001701.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001702 |  | PASS | test_data/TD-TC-001702.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001703 |  | PASS | test_data/TD-TC-001703.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001704 |  | PASS | test_data/TD-TC-001704.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001710 |  | PASS | test_data/TD-TC-001710.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001711 |  | PASS | test_data/TD-TC-001711.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001712 |  | PASS | test_data/TD-TC-001712.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001713 |  | PASS | test_data/TD-TC-001713.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001714 |  | PASS | test_data/TD-TC-001714.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001715 |  | PASS | test_data/TD-TC-001715.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001716 |  | PASS | test_data/TD-TC-001716.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001717 |  | REJECT | test_data/TD-TC-001717.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001718 |  | REJECT | test_data/TD-TC-001718.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001719 |  | PASS | test_data/TD-TC-001719.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001720 |  | PASS | test_data/TD-TC-001720.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001721 |  | PASS | test_data/TD-TC-001721.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001722 |  | PASS | step 1: test_data/TD-TC-001722.step1.purchase.json; step 2: test_data/TD-TC-001722.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001723 |  | PASS | step 1: test_data/TD-TC-001723.step1.purchase.json; step 2: test_data/TD-TC-001723.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001724 |  | PASS | step 1: test_data/TD-TC-001724.step1.purchase.json; step 2: test_data/TD-TC-001724.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001725 |  | PASS | step 1: test_data/TD-TC-001725.step1.purchase.json; step 2: test_data/TD-TC-001725.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001726 |  | PASS | step 1: test_data/TD-TC-001726.step1.purchase.json; step 2: test_data/TD-TC-001726.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001727 |  | PASS | step 1: test_data/TD-TC-001727.step1.purchase.json; step 2: test_data/TD-TC-001727.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001728 |  | PASS | step 1: test_data/TD-TC-001728.step1.purchase.json; step 2: test_data/TD-TC-001728.step2.timeout-reversal.json; step 3: test_data/TD-TC-001728.step3.timeout-reversal.json; step 4: test_data/TD-TC-001728.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001729 |  | PASS | step 1: test_data/TD-TC-001729.step1.purchase.json; step 2: test_data/TD-TC-001729.step2.reversal.json; step 3: test_data/TD-TC-001729.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001730 |  | PASS | step 1: test_data/TD-TC-001730.step1.purchase.json; step 2: test_data/TD-TC-001730.step2.timeout-reversal.json; step 3: test_data/TD-TC-001730.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001731 |  | PASS | step 1: test_data/TD-TC-001731.step1.purchase.json; step 2: test_data/TD-TC-001731.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001733 |  | PASS | test_data/TD-TC-001733.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001734 |  | PASS | test_data/TD-TC-001734.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001735 |  | PASS | test_data/TD-TC-001735.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001415 |  | PASS | test_data/TD-TC-001415.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001416 |  | PASS | test_data/TD-TC-001416.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001417 |  | PASS | test_data/TD-TC-001417.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001418 |  | PASS | test_data/TD-TC-001418.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001419 |  | PASS | test_data/TD-TC-001419.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001420 |  | PASS | test_data/TD-TC-001420.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001421 |  | PASS | test_data/TD-TC-001421.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001422 |  | PASS | test_data/TD-TC-001422.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001423 |  | PASS | test_data/TD-TC-001423.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001424 |  | PASS | test_data/TD-TC-001424.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001425 |  | PASS | test_data/TD-TC-001425.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001426 |  | PASS | test_data/TD-TC-001426.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001427 |  | PASS | test_data/TD-TC-001427.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001428 |  | PASS | test_data/TD-TC-001428.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001429 |  | PASS | test_data/TD-TC-001429.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001430 |  | PASS | test_data/TD-TC-001430.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001431 |  | PASS | test_data/TD-TC-001431.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001432 |  | PASS | test_data/TD-TC-001432.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001433 |  | PASS | test_data/TD-TC-001433.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001434 |  | PASS | test_data/TD-TC-001434.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001435 |  | REJECT | test_data/TD-TC-001435.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001436 |  | REJECT | test_data/TD-TC-001436.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001437 |  | PASS | test_data/TD-TC-001437.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001438 |  | PASS | test_data/TD-TC-001438.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001439 |  | PASS | test_data/TD-TC-001439.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001440 |  | PASS | step 1: test_data/TD-TC-001440.step1.purchase.json; step 2: test_data/TD-TC-001440.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001441 |  | PASS | step 1: test_data/TD-TC-001441.step1.purchase.json; step 2: test_data/TD-TC-001441.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001442 |  | PASS | step 1: test_data/TD-TC-001442.step1.purchase.json; step 2: test_data/TD-TC-001442.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001443 |  | PASS | step 1: test_data/TD-TC-001443.step1.purchase.json; step 2: test_data/TD-TC-001443.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001444 |  | PASS | step 1: test_data/TD-TC-001444.step1.purchase.json; step 2: test_data/TD-TC-001444.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001445 |  | PASS | step 1: test_data/TD-TC-001445.step1.purchase.json; step 2: test_data/TD-TC-001445.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001446 |  | PASS | step 1: test_data/TD-TC-001446.step1.purchase.json; step 2: test_data/TD-TC-001446.step2.timeout-reversal.json; step 3: test_data/TD-TC-001446.step3.timeout-reversal.json; step 4: test_data/TD-TC-001446.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001447 |  | PASS | step 1: test_data/TD-TC-001447.step1.purchase.json; step 2: test_data/TD-TC-001447.step2.reversal.json; step 3: test_data/TD-TC-001447.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001448 |  | PASS | step 1: test_data/TD-TC-001448.step1.purchase.json; step 2: test_data/TD-TC-001448.step2.timeout-reversal.json; step 3: test_data/TD-TC-001448.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001449 |  | PASS | step 1: test_data/TD-TC-001449.step1.purchase.json; step 2: test_data/TD-TC-001449.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001450 |  | PASS | test_data/TD-TC-001450.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001451 |  | PASS | test_data/TD-TC-001451.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001452 |  | PASS | test_data/TD-TC-001452.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001453 |  | PASS | test_data/TD-TC-001453.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001454 |  | PASS | test_data/TD-TC-001454.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001455 |  | PASS | test_data/TD-TC-001455.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001456 |  | REJECT | test_data/TD-TC-001456.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001457 |  | REJECT | test_data/TD-TC-001457.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002115 |  | PASS | test_data/TD-TC-002115.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@MCC_5542 | business_scenario | request | TC-002110 |  | PASS | test_data/TD-TC-002110.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002031 |  | PASS | test_data/TD-TC-002031.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002032 |  | PASS | test_data/TD-TC-002032.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002033 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002034 |  | PASS | step 1: test_data/TD-TC-002034.step1.purchase.json; step 2: test_data/TD-TC-002034.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002035 |  | PASS | test_data/TD-TC-002035.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002036 |  | PASS | test_data/TD-TC-002036.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001458 |  | PASS | test_data/TD-TC-001458.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001459 |  | PASS | test_data/TD-TC-001459.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001460 |  | PASS | test_data/TD-TC-001460.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001461 |  | PASS | test_data/TD-TC-001461.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001462 |  | PASS | test_data/TD-TC-001462.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001463 |  | PASS | test_data/TD-TC-001463.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001464 |  | PASS | test_data/TD-TC-001464.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001465 |  | PASS | test_data/TD-TC-001465.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001466 |  | PASS | test_data/TD-TC-001466.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001467 |  | PASS | test_data/TD-TC-001467.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001468 |  | PASS | test_data/TD-TC-001468.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001469 |  | PASS | test_data/TD-TC-001469.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001470 |  | PASS | test_data/TD-TC-001470.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001471 |  | PASS | test_data/TD-TC-001471.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001472 |  | PASS | test_data/TD-TC-001472.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001473 |  | PASS | test_data/TD-TC-001473.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001474 |  | PASS | test_data/TD-TC-001474.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001475 |  | PASS | test_data/TD-TC-001475.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001476 |  | PASS | test_data/TD-TC-001476.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001477 |  | PASS | test_data/TD-TC-001477.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001478 |  | REJECT | test_data/TD-TC-001478.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001479 |  | REJECT | test_data/TD-TC-001479.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001480 |  | PASS | test_data/TD-TC-001480.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001481 |  | PASS | test_data/TD-TC-001481.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001482 |  | PASS | step 1: test_data/TD-TC-001482.step1.purchase.json; step 2: test_data/TD-TC-001482.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001483 |  | PASS | step 1: test_data/TD-TC-001483.step1.purchase.json; step 2: test_data/TD-TC-001483.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001484 |  | PASS | step 1: test_data/TD-TC-001484.step1.purchase.json; step 2: test_data/TD-TC-001484.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001485 |  | PASS | step 1: test_data/TD-TC-001485.step1.purchase.json; step 2: test_data/TD-TC-001485.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001486 |  | PASS | step 1: test_data/TD-TC-001486.step1.purchase.json; step 2: test_data/TD-TC-001486.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001487 |  | PASS | step 1: test_data/TD-TC-001487.step1.purchase.json; step 2: test_data/TD-TC-001487.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001488 |  | PASS | step 1: test_data/TD-TC-001488.step1.purchase.json; step 2: test_data/TD-TC-001488.step2.timeout-reversal.json; step 3: test_data/TD-TC-001488.step3.timeout-reversal.json; step 4: test_data/TD-TC-001488.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001489 |  | PASS | step 1: test_data/TD-TC-001489.step1.purchase.json; step 2: test_data/TD-TC-001489.step2.reversal.json; step 3: test_data/TD-TC-001489.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001490 |  | PASS | step 1: test_data/TD-TC-001490.step1.purchase.json; step 2: test_data/TD-TC-001490.step2.timeout-reversal.json; step 3: test_data/TD-TC-001490.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001491 |  | PASS | step 1: test_data/TD-TC-001491.step1.purchase.json; step 2: test_data/TD-TC-001491.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001492 |  | PASS | test_data/TD-TC-001492.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001493 |  | PASS | test_data/TD-TC-001493.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001494 |  | PASS | test_data/TD-TC-001494.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001495 |  | PASS | test_data/TD-TC-001495.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001496 |  | PASS | test_data/TD-TC-001496.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001497 |  | PASS | test_data/TD-TC-001497.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001498 |  | REJECT | test_data/TD-TC-001498.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001499 |  | REJECT | test_data/TD-TC-001499.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002116 |  | PASS | test_data/TD-TC-002116.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002120 |  | PASS | test_data/TD-TC-002120.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@MCC_5542 | business_scenario | request | TC-002111 |  | PASS | test_data/TD-TC-002111.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002037 |  | PASS | test_data/TD-TC-002037.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002038 |  | PASS | test_data/TD-TC-002038.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002039 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002040 |  | PASS | step 1: test_data/TD-TC-002040.step1.purchase.json; step 2: test_data/TD-TC-002040.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002041 |  | PASS | test_data/TD-TC-002041.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002042 |  | PASS | test_data/TD-TC-002042.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001652 |  | PASS | test_data/TD-TC-001652.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001654 |  | PASS | test_data/TD-TC-001654.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001655 |  | PASS | test_data/TD-TC-001655.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001656 |  | PASS | test_data/TD-TC-001656.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001657 |  | PASS | test_data/TD-TC-001657.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001659 |  | PASS | test_data/TD-TC-001659.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001660 |  | PASS | test_data/TD-TC-001660.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001661 |  | PASS | test_data/TD-TC-001661.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001662 |  | PASS | test_data/TD-TC-001662.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001668 |  | PASS | test_data/TD-TC-001668.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001669 |  | PASS | test_data/TD-TC-001669.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001670 |  | PASS | test_data/TD-TC-001670.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001671 |  | PASS | test_data/TD-TC-001671.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001672 |  | REJECT | test_data/TD-TC-001672.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001673 |  | REJECT | test_data/TD-TC-001673.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001674 |  | PASS | test_data/TD-TC-001674.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001675 |  | PASS | step 1: test_data/TD-TC-001675.step1.purchase.json; step 2: test_data/TD-TC-001675.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001676 |  | PASS | step 1: test_data/TD-TC-001676.step1.purchase.json; step 2: test_data/TD-TC-001676.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001677 |  | PASS | step 1: test_data/TD-TC-001677.step1.purchase.json; step 2: test_data/TD-TC-001677.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001678 |  | PASS | step 1: test_data/TD-TC-001678.step1.purchase.json; step 2: test_data/TD-TC-001678.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001679 |  | PASS | step 1: test_data/TD-TC-001679.step1.purchase.json; step 2: test_data/TD-TC-001679.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001680 |  | PASS | step 1: test_data/TD-TC-001680.step1.purchase.json; step 2: test_data/TD-TC-001680.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001681 |  | PASS | step 1: test_data/TD-TC-001681.step1.purchase.json; step 2: test_data/TD-TC-001681.step2.timeout-reversal.json; step 3: test_data/TD-TC-001681.step3.timeout-reversal.json; step 4: test_data/TD-TC-001681.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001682 |  | PASS | step 1: test_data/TD-TC-001682.step1.purchase.json; step 2: test_data/TD-TC-001682.step2.reversal.json; step 3: test_data/TD-TC-001682.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001683 |  | PASS | step 1: test_data/TD-TC-001683.step1.purchase.json; step 2: test_data/TD-TC-001683.step2.timeout-reversal.json; step 3: test_data/TD-TC-001683.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001684 |  | PASS | step 1: test_data/TD-TC-001684.step1.purchase.json; step 2: test_data/TD-TC-001684.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001687 |  | PASS | test_data/TD-TC-001687.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001688 |  | PASS | test_data/TD-TC-001688.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001689 |  | PASS | test_data/TD-TC-001689.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001500 |  | PASS | test_data/TD-TC-001500.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001502 |  | PASS | test_data/TD-TC-001502.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001503 |  | PASS | test_data/TD-TC-001503.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001504 |  | PASS | test_data/TD-TC-001504.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001505 |  | PASS | test_data/TD-TC-001505.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001507 |  | PASS | test_data/TD-TC-001507.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001508 |  | PASS | test_data/TD-TC-001508.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001509 |  | PASS | test_data/TD-TC-001509.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001510 |  | PASS | test_data/TD-TC-001510.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001516 |  | PASS | test_data/TD-TC-001516.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001517 |  | PASS | test_data/TD-TC-001517.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001518 |  | PASS | test_data/TD-TC-001518.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001519 |  | PASS | test_data/TD-TC-001519.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001520 |  | PASS | test_data/TD-TC-001520.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001521 |  | REJECT | test_data/TD-TC-001521.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001522 |  | REJECT | test_data/TD-TC-001522.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001523 |  | PASS | test_data/TD-TC-001523.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001524 |  | PASS | test_data/TD-TC-001524.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001525 |  | PASS | test_data/TD-TC-001525.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001526 |  | PASS | step 1: test_data/TD-TC-001526.step1.purchase.json; step 2: test_data/TD-TC-001526.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001527 |  | PASS | step 1: test_data/TD-TC-001527.step1.purchase.json; step 2: test_data/TD-TC-001527.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001528 |  | PASS | step 1: test_data/TD-TC-001528.step1.purchase.json; step 2: test_data/TD-TC-001528.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001529 |  | PASS | step 1: test_data/TD-TC-001529.step1.purchase.json; step 2: test_data/TD-TC-001529.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001530 |  | PASS | step 1: test_data/TD-TC-001530.step1.purchase.json; step 2: test_data/TD-TC-001530.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001531 |  | PASS | step 1: test_data/TD-TC-001531.step1.purchase.json; step 2: test_data/TD-TC-001531.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001532 |  | PASS | step 1: test_data/TD-TC-001532.step1.purchase.json; step 2: test_data/TD-TC-001532.step2.timeout-reversal.json; step 3: test_data/TD-TC-001532.step3.timeout-reversal.json; step 4: test_data/TD-TC-001532.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001533 |  | PASS | step 1: test_data/TD-TC-001533.step1.purchase.json; step 2: test_data/TD-TC-001533.step2.reversal.json; step 3: test_data/TD-TC-001533.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001534 |  | PASS | step 1: test_data/TD-TC-001534.step1.purchase.json; step 2: test_data/TD-TC-001534.step2.timeout-reversal.json; step 3: test_data/TD-TC-001534.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001535 |  | PASS | step 1: test_data/TD-TC-001535.step1.purchase.json; step 2: test_data/TD-TC-001535.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001538 |  | PASS | test_data/TD-TC-001538.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001539 |  | PASS | test_data/TD-TC-001539.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001540 |  | PASS | test_data/TD-TC-001540.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001544 |  | PASS | test_data/TD-TC-001544.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001560 |  | PASS | test_data/TD-TC-001560.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-001569 |  | PASS | test_data/TD-TC-001569.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002043 |  | PASS | test_data/TD-TC-002043.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002045 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002046 |  | PASS | step 1: test_data/TD-TC-002046.step1.purchase.json; step 2: test_data/TD-TC-002046.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002048 |  | PASS | test_data/TD-TC-002048.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001611 |  | PASS | test_data/TD-TC-001611.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001613 |  | PASS | test_data/TD-TC-001613.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001614 |  | PASS | test_data/TD-TC-001614.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001615 |  | PASS | test_data/TD-TC-001615.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001616 |  | PASS | test_data/TD-TC-001616.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001618 |  | PASS | test_data/TD-TC-001618.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001619 |  | PASS | test_data/TD-TC-001619.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001620 |  | PASS | test_data/TD-TC-001620.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001621 |  | PASS | test_data/TD-TC-001621.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001627 |  | PASS | test_data/TD-TC-001627.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001628 |  | PASS | test_data/TD-TC-001628.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001629 |  | PASS | test_data/TD-TC-001629.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001630 |  | PASS | test_data/TD-TC-001630.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001631 |  | REJECT | test_data/TD-TC-001631.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001632 |  | REJECT | test_data/TD-TC-001632.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001633 |  | PASS | test_data/TD-TC-001633.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001634 |  | PASS | step 1: test_data/TD-TC-001634.step1.purchase.json; step 2: test_data/TD-TC-001634.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001635 |  | PASS | step 1: test_data/TD-TC-001635.step1.purchase.json; step 2: test_data/TD-TC-001635.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001636 |  | PASS | step 1: test_data/TD-TC-001636.step1.purchase.json; step 2: test_data/TD-TC-001636.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001637 |  | PASS | step 1: test_data/TD-TC-001637.step1.purchase.json; step 2: test_data/TD-TC-001637.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001638 |  | PASS | step 1: test_data/TD-TC-001638.step1.purchase.json; step 2: test_data/TD-TC-001638.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001639 |  | PASS | step 1: test_data/TD-TC-001639.step1.purchase.json; step 2: test_data/TD-TC-001639.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001640 |  | PASS | step 1: test_data/TD-TC-001640.step1.purchase.json; step 2: test_data/TD-TC-001640.step2.timeout-reversal.json; step 3: test_data/TD-TC-001640.step3.timeout-reversal.json; step 4: test_data/TD-TC-001640.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001641 |  | PASS | step 1: test_data/TD-TC-001641.step1.purchase.json; step 2: test_data/TD-TC-001641.step2.reversal.json; step 3: test_data/TD-TC-001641.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001642 |  | PASS | step 1: test_data/TD-TC-001642.step1.purchase.json; step 2: test_data/TD-TC-001642.step2.timeout-reversal.json; step 3: test_data/TD-TC-001642.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001643 |  | PASS | step 1: test_data/TD-TC-001643.step1.purchase.json; step 2: test_data/TD-TC-001643.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001646 |  | PASS | test_data/TD-TC-001646.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001647 |  | PASS | test_data/TD-TC-001647.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-001648 |  | PASS | test_data/TD-TC-001648.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001980 |  | PASS | test_data/TD-TC-001980.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001981 |  | PASS | step 1: test_data/TD-TC-001981.step1.return.json; step 2: test_data/TD-TC-001981.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001982 |  | PASS | step 1: test_data/TD-TC-001982.step1.return.json; step 2: test_data/TD-TC-001982.step2.void-return.json; step 3: test_data/TD-TC-001982.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001983 |  | PASS | step 1: test_data/TD-TC-001983.step1.return.json; step 2: test_data/TD-TC-001983.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001984 |  | PASS | test_data/TD-TC-001984.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-002000 |  | PASS | test_data/TD-TC-002000.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-002001 |  | PASS | step 1: test_data/TD-TC-002001.step1.return.json; step 2: test_data/TD-TC-002001.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-002002 |  | PASS | step 1: test_data/TD-TC-002002.step1.return.json; step 2: test_data/TD-TC-002002.step2.void-return.json; step 3: test_data/TD-TC-002002.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-002003 |  | PASS | step 1: test_data/TD-TC-002003.step1.return.json; step 2: test_data/TD-TC-002003.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-002004 |  | PASS | test_data/TD-TC-002004.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-CREDENTIAL_ON_FILE | business_scenario | request | TC-001995 |  | PASS | test_data/TD-TC-001995.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-CREDENTIAL_ON_FILE | business_scenario | request | TC-001996 |  | PASS | step 1: test_data/TD-TC-001996.step1.return.json; step 2: test_data/TD-TC-001996.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-CREDENTIAL_ON_FILE | business_scenario | request | TC-001997 |  | PASS | step 1: test_data/TD-TC-001997.step1.return.json; step 2: test_data/TD-TC-001997.step2.void-return.json; step 3: test_data/TD-TC-001997.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-CREDENTIAL_ON_FILE | business_scenario | request | TC-001998 |  | PASS | step 1: test_data/TD-TC-001998.step1.return.json; step 2: test_data/TD-TC-001998.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-CREDENTIAL_ON_FILE | business_scenario | request | TC-001999 |  | PASS | test_data/TD-TC-001999.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACT | business_scenario | request | TC-001963 |  | PASS | test_data/TD-TC-001963.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACT | business_scenario | request | TC-001964 |  | PASS | step 1: test_data/TD-TC-001964.step1.return.json; step 2: test_data/TD-TC-001964.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACT | business_scenario | request | TC-001965 |  | PASS | step 1: test_data/TD-TC-001965.step1.return.json; step 2: test_data/TD-TC-001965.step2.void-return.json; step 3: test_data/TD-TC-001965.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACT | business_scenario | request | TC-001966 |  | PASS | step 1: test_data/TD-TC-001966.step1.return.json; step 2: test_data/TD-TC-001966.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACT | business_scenario | request | TC-001967 |  | PASS | test_data/TD-TC-001967.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACT | business_scenario | request | TC-001968 |  | PASS | test_data/TD-TC-001968.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACT | business_scenario | request | TC-002119 |  | PASS | test_data/TD-TC-002119.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-001969 |  | PASS | test_data/TD-TC-001969.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-001970 |  | PASS | step 1: test_data/TD-TC-001970.step1.return.json; step 2: test_data/TD-TC-001970.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-001971 |  | PASS | step 1: test_data/TD-TC-001971.step1.return.json; step 2: test_data/TD-TC-001971.step2.void-return.json; step 3: test_data/TD-TC-001971.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-001972 |  | PASS | step 1: test_data/TD-TC-001972.step1.return.json; step 2: test_data/TD-TC-001972.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-001973 |  | PASS | test_data/TD-TC-001973.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-001974 |  | PASS | test_data/TD-TC-001974.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-002113 |  | PASS | test_data/TD-TC-002113.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_FALLBACK | business_scenario | request | TC-001990 |  | PASS | test_data/TD-TC-001990.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_FALLBACK | business_scenario | request | TC-001991 |  | PASS | step 1: test_data/TD-TC-001991.step1.return.json; step 2: test_data/TD-TC-001991.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_FALLBACK | business_scenario | request | TC-001992 |  | PASS | step 1: test_data/TD-TC-001992.step1.return.json; step 2: test_data/TD-TC-001992.step2.void-return.json; step 3: test_data/TD-TC-001992.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_FALLBACK | business_scenario | request | TC-001993 |  | PASS | step 1: test_data/TD-TC-001993.step1.return.json; step 2: test_data/TD-TC-001993.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_FALLBACK | business_scenario | request | TC-001994 |  | PASS | test_data/TD-TC-001994.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-MAGSTRIPE | business_scenario | request | TC-001975 |  | PASS | test_data/TD-TC-001975.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-MAGSTRIPE | business_scenario | request | TC-001976 |  | PASS | step 1: test_data/TD-TC-001976.step1.return.json; step 2: test_data/TD-TC-001976.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-MAGSTRIPE | business_scenario | request | TC-001977 |  | PASS | step 1: test_data/TD-TC-001977.step1.return.json; step 2: test_data/TD-TC-001977.step2.void-return.json; step 3: test_data/TD-TC-001977.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-MAGSTRIPE | business_scenario | request | TC-001978 |  | PASS | step 1: test_data/TD-TC-001978.step1.return.json; step 2: test_data/TD-TC-001978.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-MAGSTRIPE | business_scenario | request | TC-001979 |  | PASS | test_data/TD-TC-001979.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-MANUAL | business_scenario | request | TC-001985 |  | PASS | test_data/TD-TC-001985.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-MANUAL | business_scenario | request | TC-001986 |  | PASS | step 1: test_data/TD-TC-001986.step1.return.json; step 2: test_data/TD-TC-001986.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-MANUAL | business_scenario | request | TC-001987 |  | PASS | step 1: test_data/TD-TC-001987.step1.return.json; step 2: test_data/TD-TC-001987.step2.void-return.json; step 3: test_data/TD-TC-001987.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-MANUAL | business_scenario | request | TC-001988 |  | PASS | step 1: test_data/TD-TC-001988.step1.return.json; step 2: test_data/TD-TC-001988.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-MANUAL | business_scenario | request | TC-001989 |  | PASS | test_data/TD-TC-001989.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-MANUAL | business_scenario | request | TC-002114 |  | PASS | test_data/TD-TC-002114.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-12B94100 | BUYPASS ATL105 MasterCard Credit | TS-ATL105-CREDIT-MASTERCARD-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-12B94100 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 MasterCard Credit
Segment `UNMAPPED` · Source page 511 · Derivation `business_requirement`

- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001855** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe — TC-001855 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001855.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001856** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe — TC-001856 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001856.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001857** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe — TC-001857 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001857.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001857.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001857.step2.cancellation.json`
  - **TC-001858** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe — TC-001858 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001858.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001858.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001858.step2.completion.json`
  - **TC-001859** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe — TC-001859 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001859.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001859.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001859.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-001859.step3.reversal.json`
  - **TC-001860** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe — TC-001860 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001860.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001860.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001860.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001860.step3.timeout-reversal.json`
  - **TC-001861** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe — TC-001861 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001861.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001861.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001861.step2.completion.json`
  - **TC-001862** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe — TC-001862 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001862.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001862.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001862.step2.completion.json`
  - **TC-001863** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe — TC-001863 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001863.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001863.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001863.step2.cancellation.json`
  - **TC-001864** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe — TC-001864 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001864.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001864.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-001864.step2.split-tender.json`
  - **TC-001865** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe — TC-001865 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001865.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001865.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001865.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-001865.step3.cancellation.json`
  - **TC-001866** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe — TC-001866 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001866.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001866.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001866.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001866.step3.totals.json`
  - **TC-001867** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe — TC-001867 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001867.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001867.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001867.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001867.step3.totals.json`
  - **TC-001868** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe — TC-001868 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001868.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001868.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001868.step2.totals.json`
  - **TC-001869** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe — TC-001869 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001869.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001869.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001869.step2.completion.json`
  - **TC-001870** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe — TC-001870 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001870.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002092** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe — TC-002092 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002092.json` — 4 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002093** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe — TC-002093 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002093.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002093.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-002093.step2.cancellation.json`
  - **TC-002094** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe — TC-002094 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002094.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002094.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002094.step2.completion.json`
  - **TC-002095** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe — TC-002095 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002095.step1.auth-only.json` — 4 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002095.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002095.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002095.step3.timeout-reversal.json`
  - **TC-002096** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe — TC-002096 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002096.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002096.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002096.step2.completion.json`
  - **TC-002097** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe — TC-002097 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002097.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002097.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002097.step2.completion.json`
  - **TC-002098** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe — TC-002098 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002098.step1.auth-only.json` — 4 segments, 72 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002098.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-002098.step2.cancellation.json`
  - **TC-002099** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe — TC-002099 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002099.step1.auth-only.json` — 4 segments, 71 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002099.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-002099.step2.split-tender.json`
  - **TC-002100** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe — TC-002100 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002100.step1.auth-only.json` — 4 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002100.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-002100.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-002100.step3.cancellation.json`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001919** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device — TC-001919 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001919.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001920** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device — TC-001920 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001920.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001921** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device — TC-001921 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001921.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001921.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001921.step2.cancellation.json`
  - **TC-001922** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device — TC-001922 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001922.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001922.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001922.step2.completion.json`
  - **TC-001923** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device — TC-001923 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001923.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001923.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001923.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-001923.step3.reversal.json`
  - **TC-001924** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device — TC-001924 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001924.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001924.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001924.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001924.step3.timeout-reversal.json`
  - **TC-001925** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device — TC-001925 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001925.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001925.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001925.step2.completion.json`
  - **TC-001926** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device — TC-001926 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001926.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001926.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001926.step2.completion.json`
  - **TC-001927** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device — TC-001927 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001927.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001927.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001927.step2.cancellation.json`
  - **TC-001928** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device — TC-001928 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001928.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001928.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-001928.step2.split-tender.json`
  - **TC-001929** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device — TC-001929 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001929.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001929.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001929.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-001929.step3.cancellation.json`
  - **TC-001930** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device — TC-001930 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001930.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001930.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001930.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001930.step3.totals.json`
  - **TC-001931** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device — TC-001931 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001931.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001931.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001931.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001931.step3.totals.json`
  - **TC-001932** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device — TC-001932 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001932.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001932.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001932.step2.totals.json`
  - **TC-001933** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device — TC-001933 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001933.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001933.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001933.step2.completion.json`
  - **TC-001934** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device — TC-001934 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001934.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002101** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device — TC-002101 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002101.json` — 4 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002102** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device — TC-002102 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002102.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002102.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-002102.step2.cancellation.json`
  - **TC-002103** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device — TC-002103 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002103.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002103.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002103.step2.completion.json`
  - **TC-002104** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device — TC-002104 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002104.step1.auth-only.json` — 4 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002104.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002104.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002104.step3.timeout-reversal.json`
  - **TC-002105** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device — TC-002105 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002105.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002105.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002105.step2.completion.json`
  - **TC-002106** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device — TC-002106 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002106.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002106.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002106.step2.completion.json`
  - **TC-002107** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device — TC-002107 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002107.step1.auth-only.json` — 4 segments, 72 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002107.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-002107.step2.cancellation.json`
  - **TC-002108** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device — TC-002108 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002108.step1.auth-only.json` — 4 segments, 71 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002108.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-002108.step2.split-tender.json`
  - **TC-002109** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device — TC-002109 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002109.step1.auth-only.json` — 4 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002109.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-002109.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-002109.step3.cancellation.json`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-CREDENTIAL_ON_FILE** — BUYPASS ATL105 MasterCard Credit Authorization Only – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001903** — BUYPASS ATL105 MasterCard Credit Authorization Only – Credential on File — TC-001903 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001903.json` — 3 segments, 39 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001904** — BUYPASS ATL105 MasterCard Credit Authorization Only – Credential on File — TC-001904 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001904.json` — 3 segments, 42 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001905** — BUYPASS ATL105 MasterCard Credit Authorization Only – Credential on File — TC-001905 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001905.step1.auth-only.json` — 3 segments, 78 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001905.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001905.step2.cancellation.json`
  - **TC-001906** — BUYPASS ATL105 MasterCard Credit Authorization Only – Credential on File — TC-001906 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001906.step1.auth-only.json` — 3 segments, 78 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001906.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001906.step2.completion.json`
  - **TC-001907** — BUYPASS ATL105 MasterCard Credit Authorization Only – Credential on File — TC-001907 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001907.step1.auth-only.json` — 3 segments, 117 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001907.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001907.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-001907.step3.reversal.json`
  - **TC-001908** — BUYPASS ATL105 MasterCard Credit Authorization Only – Credential on File — TC-001908 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001908.step1.auth-only.json` — 3 segments, 117 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001908.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001908.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001908.step3.timeout-reversal.json`
  - **TC-001909** — BUYPASS ATL105 MasterCard Credit Authorization Only – Credential on File — TC-001909 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001909.step1.auth-only.json` — 3 segments, 78 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001909.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001909.step2.completion.json`
  - **TC-001910** — BUYPASS ATL105 MasterCard Credit Authorization Only – Credential on File — TC-001910 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001910.step1.auth-only.json` — 3 segments, 78 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001910.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001910.step2.completion.json`
  - **TC-001911** — BUYPASS ATL105 MasterCard Credit Authorization Only – Credential on File — TC-001911 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001911.step1.auth-only.json` — 3 segments, 78 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001911.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001911.step2.cancellation.json`
  - **TC-001912** — BUYPASS ATL105 MasterCard Credit Authorization Only – Credential on File — TC-001912 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001912.step1.auth-only.json` — 3 segments, 77 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001912.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-001912.step2.split-tender.json`
  - **TC-001913** — BUYPASS ATL105 MasterCard Credit Authorization Only – Credential on File — TC-001913 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001913.step1.auth-only.json` — 3 segments, 117 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001913.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001913.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-001913.step3.cancellation.json`
  - **TC-001914** — BUYPASS ATL105 MasterCard Credit Authorization Only – Credential on File — TC-001914 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001914.step1.auth-only.json` — 4 segments, 92 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001914.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001914.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001914.step3.totals.json`
  - **TC-001915** — BUYPASS ATL105 MasterCard Credit Authorization Only – Credential on File — TC-001915 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001915.step1.auth-only.json` — 4 segments, 95 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001915.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001915.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001915.step3.totals.json`
  - **TC-001916** — BUYPASS ATL105 MasterCard Credit Authorization Only – Credential on File — TC-001916 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001916.step1.auth-only.json` — 4 segments, 56 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001916.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001916.step2.totals.json`
  - **TC-001917** — BUYPASS ATL105 MasterCard Credit Authorization Only – Credential on File — TC-001917 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001917.step1.auth-only.json` — 3 segments, 78 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001917.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001917.step2.completion.json`
  - **TC-001918** — BUYPASS ATL105 MasterCard Credit Authorization Only – Credential on File — TC-001918 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001918.json` — 3 segments, 39 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001801** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-001801 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001801.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001802** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-001802 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001802.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001803** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-001803 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001803.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001803.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001803.step2.cancellation.json`
  - **TC-001804** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-001804 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001804.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001804.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001804.step2.completion.json`
  - **TC-001805** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-001805 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001805.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001805.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001805.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-001805.step3.reversal.json`
  - **TC-001806** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-001806 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001806.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001806.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001806.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001806.step3.timeout-reversal.json`
  - **TC-001807** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-001807 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001807.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001807.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001807.step2.completion.json`
  - **TC-001808** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-001808 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001808.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001808.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001808.step2.completion.json`
  - **TC-001809** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-001809 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001809.step1.auth-only.json` — 4 segments, 66 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001809.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001809.step2.cancellation.json`
  - **TC-001810** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-001810 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001810.step1.auth-only.json` — 4 segments, 77 elements (24 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001810.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-001810.step2.split-tender.json`
  - **TC-001811** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-001811 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001811.step1.auth-only.json` — 4 segments, 69 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001811.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001811.step2.completion.json`
  - **TC-001812** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-001812 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001812.step1.auth-only.json` — 4 segments, 69 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001812.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001812.step2.completion.json`
  - **TC-001813** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-001813 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001813.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001813.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001813.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-001813.step3.cancellation.json`
  - **TC-001814** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-001814 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001814.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001814.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001814.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001814.step3.totals.json`
  - **TC-001815** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-001815 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001815.step1.auth-only.json` — 5 segments, 83 elements (30 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001815.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001815.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001815.step3.totals.json`
  - **TC-001816** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-001816 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001816.step1.auth-only.json` — 5 segments, 56 elements (17 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001816.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001816.step2.totals.json`
  - **TC-001817** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-001817 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001817.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001818** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-001818 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001818.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001818.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001818.step2.completion.json`
  - **TC-001819** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-001819 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001819.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002061** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-002061 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002061.json` — 5 segments, 48 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002062** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-002062 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002062.step1.auth-only.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002062.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-002062.step2.cancellation.json`
  - **TC-002063** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-002063 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002063.step1.auth-only.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002063.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002063.step2.completion.json`
  - **TC-002064** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-002064 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002064.step1.auth-only.json` — 5 segments, 120 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002064.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002064.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002064.step3.timeout-reversal.json`
  - **TC-002065** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-002065 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002065.step1.auth-only.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002065.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002065.step2.completion.json`
  - **TC-002066** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-002066 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002066.step1.auth-only.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002066.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002066.step2.completion.json`
  - **TC-002067** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-002067 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002067.step1.auth-only.json` — 5 segments, 84 elements (25 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002067.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-002067.step2.cancellation.json`
  - **TC-002068** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-002068 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002068.step1.auth-only.json` — 5 segments, 95 elements (27 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002068.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-002068.step2.split-tender.json`
  - **TC-002069** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-002069 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002069.step1.auth-only.json` — 5 segments, 87 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002069.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002069.step2.completion.json`
  - **TC-002070** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-002070 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002070.step1.auth-only.json` — 5 segments, 87 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002070.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002070.step2.completion.json`
  - **TC-002071** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip — TC-002071 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002071.step1.auth-only.json` — 5 segments, 120 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002071.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-002071.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-002071.step3.cancellation.json`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACT@UTILITIES-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001820** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-001820 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001820.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001821** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-001821 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001821.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001822** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-001822 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001822.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001822.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001822.step2.cancellation.json`
  - **TC-001823** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-001823 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001823.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001823.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001823.step2.completion.json`
  - **TC-001824** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-001824 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001824.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001824.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001824.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-001824.step3.reversal.json`
  - **TC-001825** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-001825 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001825.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001825.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001825.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001825.step3.timeout-reversal.json`
  - **TC-001826** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-001826 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001826.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001826.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001826.step2.completion.json`
  - **TC-001827** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-001827 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001827.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001827.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001827.step2.completion.json`
  - **TC-001828** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-001828 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001828.step1.auth-only.json` — 4 segments, 66 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001828.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001828.step2.cancellation.json`
  - **TC-001829** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-001829 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001829.step1.auth-only.json` — 4 segments, 77 elements (24 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001829.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-001829.step2.split-tender.json`
  - **TC-001830** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-001830 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001830.step1.auth-only.json` — 4 segments, 69 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001830.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001830.step2.completion.json`
  - **TC-001831** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-001831 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001831.step1.auth-only.json` — 4 segments, 69 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001831.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001831.step2.completion.json`
  - **TC-001832** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-001832 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001832.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001832.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001832.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-001832.step3.cancellation.json`
  - **TC-001833** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-001833 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001833.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001833.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001833.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001833.step3.totals.json`
  - **TC-001834** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-001834 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001834.step1.auth-only.json` — 5 segments, 83 elements (30 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001834.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001834.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001834.step3.totals.json`
  - **TC-001835** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-001835 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001835.step1.auth-only.json` — 5 segments, 56 elements (17 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001835.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001835.step2.totals.json`
  - **TC-001836** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-001836 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001836.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001837** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-001837 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001837.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001837.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001837.step2.completion.json`
  - **TC-001838** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-001838 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001838.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002112** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-002112 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002112.json` — 4 segments, 31 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-002118** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-002118 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002118.json` — 4 segments, 33 elements (11 provisional, 0 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAA#` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002072** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-002072 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002072.json` — 5 segments, 48 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002073** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-002073 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002073.step1.auth-only.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002073.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-002073.step2.cancellation.json`
  - **TC-002074** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-002074 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002074.step1.auth-only.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002074.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002074.step2.completion.json`
  - **TC-002075** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-002075 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002075.step1.auth-only.json` — 5 segments, 120 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002075.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002075.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002075.step3.timeout-reversal.json`
  - **TC-002076** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-002076 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002076.step1.auth-only.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002076.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002076.step2.completion.json`
  - **TC-002077** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-002077 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002077.step1.auth-only.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002077.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002077.step2.completion.json`
  - **TC-002078** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-002078 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002078.step1.auth-only.json` — 5 segments, 84 elements (25 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002078.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-002078.step2.cancellation.json`
  - **TC-002079** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-002079 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002079.step1.auth-only.json` — 5 segments, 95 elements (27 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002079.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-002079.step2.split-tender.json`
  - **TC-002080** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-002080 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002080.step1.auth-only.json` — 5 segments, 87 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002080.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002080.step2.completion.json`
  - **TC-002081** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-002081 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002081.step1.auth-only.json` — 5 segments, 87 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002081.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002081.step2.completion.json`
  - **TC-002082** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip — TC-002082 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002082.step1.auth-only.json` — 5 segments, 120 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002082.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-002082.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-002082.step3.cancellation.json`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001887** — BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback — TC-001887 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001887.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001888** — BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback — TC-001888 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001888.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001889** — BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback — TC-001889 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001889.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001889.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001889.step2.cancellation.json`
  - **TC-001890** — BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback — TC-001890 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001890.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001890.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001890.step2.completion.json`
  - **TC-001891** — BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback — TC-001891 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001891.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001891.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001891.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-001891.step3.reversal.json`
  - **TC-001892** — BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback — TC-001892 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001892.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001892.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001892.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001892.step3.timeout-reversal.json`
  - **TC-001893** — BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback — TC-001893 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001893.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001893.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001893.step2.completion.json`
  - **TC-001894** — BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback — TC-001894 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001894.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001894.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001894.step2.completion.json`
  - **TC-001895** — BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback — TC-001895 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001895.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001895.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001895.step2.cancellation.json`
  - **TC-001896** — BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback — TC-001896 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001896.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001896.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-001896.step2.split-tender.json`
  - **TC-001897** — BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback — TC-001897 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001897.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001897.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001897.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-001897.step3.cancellation.json`
  - **TC-001898** — BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback — TC-001898 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001898.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001898.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001898.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001898.step3.totals.json`
  - **TC-001899** — BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback — TC-001899 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001899.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001899.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001899.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001899.step3.totals.json`
  - **TC-001900** — BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback — TC-001900 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001900.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001900.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001900.step2.totals.json`
  - **TC-001901** — BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback — TC-001901 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001901.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001901.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001901.step2.completion.json`
  - **TC-001902** — BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback — TC-001902 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001902.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001839** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe — TC-001839 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001839.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001840** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe — TC-001840 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001840.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001841** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe — TC-001841 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001841.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001841.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001841.step2.cancellation.json`
  - **TC-001842** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe — TC-001842 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001842.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001842.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001842.step2.completion.json`
  - **TC-001843** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe — TC-001843 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001843.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001843.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001843.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-001843.step3.reversal.json`
  - **TC-001844** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe — TC-001844 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001844.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001844.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001844.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001844.step3.timeout-reversal.json`
  - **TC-001845** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe — TC-001845 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001845.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001845.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001845.step2.completion.json`
  - **TC-001846** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe — TC-001846 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001846.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001846.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001846.step2.completion.json`
  - **TC-001847** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe — TC-001847 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001847.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001847.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001847.step2.cancellation.json`
  - **TC-001848** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe — TC-001848 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001848.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001848.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-001848.step2.split-tender.json`
  - **TC-001849** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe — TC-001849 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001849.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001849.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001849.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-001849.step3.cancellation.json`
  - **TC-001850** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe — TC-001850 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001850.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001850.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001850.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001850.step3.totals.json`
  - **TC-001851** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe — TC-001851 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001851.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001851.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001851.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001851.step3.totals.json`
  - **TC-001852** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe — TC-001852 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001852.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001852.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001852.step2.totals.json`
  - **TC-001853** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe — TC-001853 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001853.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001853.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001853.step2.completion.json`
  - **TC-001854** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe — TC-001854 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001854.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002083** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe — TC-002083 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002083.json` — 4 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002084** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe — TC-002084 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002084.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002084.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-002084.step2.cancellation.json`
  - **TC-002085** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe — TC-002085 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002085.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002085.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002085.step2.completion.json`
  - **TC-002086** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe — TC-002086 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002086.step1.auth-only.json` — 4 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002086.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002086.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002086.step3.timeout-reversal.json`
  - **TC-002087** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe — TC-002087 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002087.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002087.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002087.step2.completion.json`
  - **TC-002088** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe — TC-002088 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002088.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002088.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002088.step2.completion.json`
  - **TC-002089** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe — TC-002089 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002089.step1.auth-only.json` — 4 segments, 72 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002089.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-002089.step2.cancellation.json`
  - **TC-002090** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe — TC-002090 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002090.step1.auth-only.json` — 4 segments, 71 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002090.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-002090.step2.split-tender.json`
  - **TC-002091** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe — TC-002091 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002091.step1.auth-only.json` — 4 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002091.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-002091.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-002091.step3.cancellation.json`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MAGSTRIPE@UTILITIES-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL** — BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001871** — BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed — TC-001871 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001871.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001872** — BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed — TC-001872 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001872.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001873** — BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed — TC-001873 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001873.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001873.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001873.step2.cancellation.json`
  - **TC-001874** — BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed — TC-001874 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001874.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001874.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001874.step2.completion.json`
  - **TC-001875** — BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed — TC-001875 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001875.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001875.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001875.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-001875.step3.reversal.json`
  - **TC-001876** — BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed — TC-001876 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001876.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001876.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001876.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001876.step3.timeout-reversal.json`
  - **TC-001877** — BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed — TC-001877 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001877.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001877.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001877.step2.completion.json`
  - **TC-001878** — BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed — TC-001878 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001878.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001878.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001878.step2.completion.json`
  - **TC-001879** — BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed — TC-001879 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001879.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001879.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001879.step2.cancellation.json`
  - **TC-001880** — BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed — TC-001880 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001880.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001880.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-001880.step2.split-tender.json`
  - **TC-001881** — BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed — TC-001881 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001881.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001881.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001881.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-001881.step3.cancellation.json`
  - **TC-001882** — BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed — TC-001882 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001882.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001882.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001882.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001882.step3.totals.json`
  - **TC-001883** — BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed — TC-001883 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001883.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001883.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001883.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001883.step3.totals.json`
  - **TC-001884** — BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed — TC-001884 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001884.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001884.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001884.step2.totals.json`
  - **TC-001885** — BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed — TC-001885 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001885.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001885.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001885.step2.completion.json`
  - **TC-001886** — BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed — TC-001886 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001886.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002016** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Magnetic Stripe — TC-002016 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002016.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-002017** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Magnetic Stripe — TC-002017 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002017.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-002017.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002017.step2.totals.json`
  - **TC-002018** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Magnetic Stripe — TC-002018 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002018.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002028** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Mobile Commerce Device — TC-002028 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002028.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-002029** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Mobile Commerce Device — TC-002029 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002029.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-002029.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002029.step2.totals.json`
  - **TC-002030** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Mobile Commerce Device — TC-002030 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002030.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-CREDENTIAL_ON_FILE** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002025** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Credential on File — TC-002025 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002025.json` — 3 segments, 39 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-002026** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Credential on File — TC-002026 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002026.step1.balance-inquiry.json` — 4 segments, 56 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 078` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-002026.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002026.step2.totals.json`
  - **TC-002027** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Credential on File — TC-002027 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002027.json` — 3 segments, 39 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACT** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002005** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contact Chip — TC-002005 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002005.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-002006** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contact Chip — TC-002006 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002006.step1.balance-inquiry.json` — 5 segments, 56 elements (21 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 042` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-002006.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002006.step2.totals.json`
  - **TC-002007** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contact Chip — TC-002007 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002007.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-002008** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contact Chip — TC-002008 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002008.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACTLESS** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002009** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contactless Chip — TC-002009 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002009.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-002010** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contactless Chip — TC-002010 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002010.step1.balance-inquiry.json` — 5 segments, 56 elements (21 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 042` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-002010.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002010.step2.totals.json`
  - **TC-002011** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contactless Chip — TC-002011 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002011.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-002012** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contactless Chip — TC-002012 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002012.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-002117** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contactless Chip — TC-002117 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002117.json` — 4 segments, 31 elements (10 provisional, 0 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 089` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_FALLBACK** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002022** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Chip Fallback — TC-002022 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002022.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-002023** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Chip Fallback — TC-002023 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002023.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-002023.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002023.step2.totals.json`
  - **TC-002024** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Chip Fallback — TC-002024 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002024.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002013** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Magnetic Stripe — TC-002013 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002013.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-002014** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Magnetic Stripe — TC-002014 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002014.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-002014.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002014.step2.totals.json`
  - **TC-002015** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Magnetic Stripe — TC-002015 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002015.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MANUAL** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002019** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Manual / Keyed — TC-002019 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002019.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-002020** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Manual / Keyed — TC-002020 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002020.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-002020.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002020.step2.totals.json`
  - **TC-002021** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Manual / Keyed — TC-002021 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002021.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MANUAL@MCC_6051** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MANUAL@MCC_6211** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001952** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Credential on File — TC-001952 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001952.json` — 3 segments, 39 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001953** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Credential on File — TC-001953 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001953.json` — 3 segments, 42 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001954** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Credential on File — TC-001954 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001954.step1.moto-auth-only.json` — 3 segments, 78 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001954.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001954.step2.cancellation.json`
  - **TC-001955** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Credential on File — TC-001955 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001955.step1.moto-auth-only.json` — 3 segments, 78 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001955.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-001955.step2.completion.json`
  - **TC-001956** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Credential on File — TC-001956 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001956.step1.moto-auth-only.json` — 3 segments, 117 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001956.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001956.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-001956.step3.cancellation.json`
  - **TC-001957** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Credential on File — TC-001957 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001957.step1.moto-auth-only.json` — 4 segments, 92 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001957.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001957.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001957.step3.totals.json`
  - **TC-001958** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Credential on File — TC-001958 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001958.step1.moto-auth-only.json` — 4 segments, 95 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001958.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-001958.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001958.step3.totals.json`
  - **TC-001959** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Credential on File — TC-001959 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001959.step1.moto-auth-only.json` — 4 segments, 56 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001959.step1.moto-auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001959.step2.totals.json`
  - **TC-001960** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Credential on File — TC-001960 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001960.step1.moto-auth-only.json` — 3 segments, 78 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001960.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-001960.step2.completion.json`
  - **TC-001961** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Credential on File — TC-001961 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001961.json` — 3 segments, 39 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001962** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Credential on File — TC-001962 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001962.json` — 3 segments, 42 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-MOTO_AUTH_ONLY-MANUAL** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001935** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001935 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001935.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001936** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001936 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001936.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001937** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001937 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001937.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001937.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001937.step2.cancellation.json`
  - **TC-001938** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001938 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001938.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001938.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-001938.step2.completion.json`
  - **TC-001939** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001939 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001939.step1.moto-auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001939.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001939.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-001939.step3.cancellation.json`
  - **TC-001940** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001940 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001940.step1.moto-auth-only.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001940.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001940.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001940.step3.totals.json`
  - **TC-001941** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001941 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001941.step1.moto-auth-only.json` — 4 segments, 71 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001941.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-001941.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001941.step3.totals.json`
  - **TC-001942** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001942 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001942.step1.moto-auth-only.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001942.step1.moto-auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001942.step2.totals.json`
  - **TC-001943** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001943 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001943.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001943.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-001943.step2.completion.json`
  - **TC-001944** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001944 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001944.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001945** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001945 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001945.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001946** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001946 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001946.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001947** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001947 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001947.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001948** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001948 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001948.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001949** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001949 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001949.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001950** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001950 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001950.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001951** — BUYPASS ATL105 MasterCard Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001951 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001951.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-MOTO_PURCHASE-CREDENTIAL_ON_FILE** — BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001791** — BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Credential on File — TC-001791 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001791.json` — 3 segments, 39 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001792** — BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Credential on File — TC-001792 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001792.step1.moto-purchase.json` — 3 segments, 78 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001792.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-001792.step2.moto-reversal.json`
  - **TC-001793** — BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Credential on File — TC-001793 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001793.step1.moto-purchase.json` — 3 segments, 78 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001793.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001793.step2.timeout-reversal.json`
  - **TC-001794** — BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Credential on File — TC-001794 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001794.step1.moto-purchase.json` — 3 segments, 78 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001794.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001794.step2.timeout-reversal.json`
  - **TC-001795** — BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Credential on File — TC-001795 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001795.step1.moto-purchase.json` — 3 segments, 117 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001795.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001795.step2.timeout-reversal.json`
    - Step 3 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001795.step3.moto-purchase.json`
  - **TC-001796** — BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Credential on File — TC-001796 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001796.step1.moto-purchase.json` — 4 segments, 92 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001796.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-001796.step2.moto-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001796.step3.totals.json`
  - **TC-001797** — BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Credential on File — TC-001797 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001797.step1.moto-purchase.json` — 4 segments, 92 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001797.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001797.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001797.step3.totals.json`
  - **TC-001798** — BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Credential on File — TC-001798 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001798.step1.moto-purchase.json` — 4 segments, 56 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001798.step1.moto-purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001798.step2.totals.json`
  - **TC-001799** — BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Credential on File — TC-001799 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001799.json` — 3 segments, 39 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001800** — BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Credential on File — TC-001800 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001800.json` — 3 segments, 42 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-MOTO_PURCHASE-MANUAL** — BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001781** — BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Manual / Keyed — TC-001781 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001781.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001782** — BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Manual / Keyed — TC-001782 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001782.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001782.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-001782.step2.moto-reversal.json`
  - **TC-001783** — BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Manual / Keyed — TC-001783 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001783.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001783.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001783.step2.timeout-reversal.json`
  - **TC-001784** — BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Manual / Keyed — TC-001784 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001784.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001784.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001784.step2.timeout-reversal.json`
  - **TC-001785** — BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Manual / Keyed — TC-001785 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001785.step1.moto-purchase.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001785.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001785.step2.timeout-reversal.json`
    - Step 3 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001785.step3.moto-purchase.json`
  - **TC-001786** — BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Manual / Keyed — TC-001786 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001786.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001786.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-001786.step2.moto-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001786.step3.totals.json`
  - **TC-001787** — BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Manual / Keyed — TC-001787 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001787.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001787.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001787.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001787.step3.totals.json`
  - **TC-001788** — BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Manual / Keyed — TC-001788 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001788.step1.moto-purchase.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001788.step1.moto-purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001788.step2.totals.json`
  - **TC-001789** — BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Manual / Keyed — TC-001789 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001789.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001790** — BUYPASS ATL105 MasterCard Credit Mail/Phone Purchase – Manual / Keyed — TC-001790 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001790.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001570** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001570 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001570.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001572** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001572.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001573** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001573 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001573.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001574** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001574 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001574.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001575** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001575 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001575.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001577** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001577 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001577.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001578** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001578 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001578.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001579** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001579 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001579.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001580** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001580 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001580.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001586** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001586 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001586.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001587** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001587.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001588** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001588.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001589** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001589.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001590** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001590 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-001590.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001591** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001591 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-001591.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001592** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001592.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 138` (spec_derived, pNone)
  - **TC-001593** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001593.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001593.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-001593.step2.reversal.json`
  - **TC-001594** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001594.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001594.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001594.step2.timeout-reversal.json`
  - **TC-001595** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001595.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001595.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-001595.step2.void.json`
  - **TC-001596** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001596.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001596.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001596.step2.timeout-reversal.json`
  - **TC-001597** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001597 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001597.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001597.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-001597.step2.split-tender.json`
  - **TC-001598** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001598.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001598.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001598.step2.timeout-reversal.json`
  - **TC-001599** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001599 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001599.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001599.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001599.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001599.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001599.step4.timeout-reversal.json`
  - **TC-001600** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001600 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001600.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001600.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-001600.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001600.step3.totals.json`
  - **TC-001601** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001601 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001601.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001601.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001601.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001601.step3.totals.json`
  - **TC-001602** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001602 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001602.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001602.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001602.step2.totals.json`
  - **TC-001605** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001605 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001605.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001606** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001606 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001606.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001607** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001607 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001607.json` — 3 segments, 30 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002049** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002049 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002049.json` — 4 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002051** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002051 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-002051 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-002052** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002052 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002052.step1.purchase.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002052.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002052.step2.timeout-reversal.json`
  - **TC-002054** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002054 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002054.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001739** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001739 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001739.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001741** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001741 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001741.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001742** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001742 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001742.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001743** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001743 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001743.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001744** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001744 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001744.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001746** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001746 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001746.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001747** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001747 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001747.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001748** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001748 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001748.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001749** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001749 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001749.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001755** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001755 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001755.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001756** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001756 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001756.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001757** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001757 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001757.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001758** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001758 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001758.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001759** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001759 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-001759.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001760** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001760 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-001760.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001761** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001761 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-001761 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-001762** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001762 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001762.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001763** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001763 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001763.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001763.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-001763.step2.reversal.json`
  - **TC-001764** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001764 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001764.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001764.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001764.step2.timeout-reversal.json`
  - **TC-001765** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001765 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001765.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001765.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-001765.step2.void.json`
  - **TC-001766** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001766 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001766.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001766.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001766.step2.timeout-reversal.json`
  - **TC-001767** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001767 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001767.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001767.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-001767.step2.split-tender.json`
  - **TC-001768** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001768 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001768.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001768.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001768.step2.timeout-reversal.json`
  - **TC-001769** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001769 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001769.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001769.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001769.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001769.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001769.step4.timeout-reversal.json`
  - **TC-001770** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001770 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001770.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001770.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-001770.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001770.step3.totals.json`
  - **TC-001771** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001771 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001771.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001771.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001771.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001771.step3.totals.json`
  - **TC-001772** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001772 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001772.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001772.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001772.step2.totals.json`
  - **TC-001775** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001775 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001775.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001776** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001776 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001776.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001777** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001777 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001777.json` — 3 segments, 30 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@MCC_5542** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002055** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-002055 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002055.json` — 4 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002057** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-002057 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-002057 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-002058** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-002058 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002058.step1.purchase.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002058.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002058.step2.timeout-reversal.json`
  - **TC-002060** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-002060 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002060.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-CREDENTIAL_ON_FILE** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001693** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001693 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001693.step1.purchase.json` — 3 segments, 81 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001693.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-001693.step2.reversal.json`
  - **TC-001694** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001694 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001694.json` — 3 segments, 39 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001696** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001696 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001696.json` — 3 segments, 42 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001697** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001697 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001697.json` — 3 segments, 42 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001698** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001698 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001698.json` — 3 segments, 42 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001699** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001699 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001699.json` — 3 segments, 42 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001701** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001701 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001701.json` — 3 segments, 42 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001702** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001702 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001702.json` — 3 segments, 42 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001703** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001703 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001703.json` — 3 segments, 42 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001704** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001704 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001704.json` — 3 segments, 42 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001710** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001710 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001710.json` — 3 segments, 42 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001711** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001711 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001711.json` — 3 segments, 42 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001712** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001712 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001712.json` — 3 segments, 42 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001713** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001713 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001713.json` — 3 segments, 42 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001714** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001714 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001714.json` — 3 segments, 42 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001715** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001715 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001715.json` — 3 segments, 39 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001716** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001716 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001716.json` — 3 segments, 39 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001717** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001717 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-001717.json` — 3 segments, 41 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001718** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001718 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-001718.json` — 3 segments, 41 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001719** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001719 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001719.json` — 3 segments, 42 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001720** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001720 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001720.json` — 3 segments, 42 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001721** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001721 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001721.json` — 3 segments, 39 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001722** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001722 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001722.step1.purchase.json` — 3 segments, 78 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001722.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-001722.step2.reversal.json`
  - **TC-001723** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001723 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001723.step1.purchase.json` — 3 segments, 78 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001723.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001723.step2.timeout-reversal.json`
  - **TC-001724** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001724 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001724.step1.purchase.json` — 3 segments, 78 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001724.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-001724.step2.void.json`
  - **TC-001725** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001725 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001725.step1.purchase.json` — 3 segments, 78 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001725.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001725.step2.timeout-reversal.json`
  - **TC-001726** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001726 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001726.step1.purchase.json` — 3 segments, 77 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001726.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-001726.step2.split-tender.json`
  - **TC-001727** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001727 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001727.step1.purchase.json` — 3 segments, 78 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001727.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001727.step2.timeout-reversal.json`
  - **TC-001728** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001728 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001728.step1.purchase.json` — 3 segments, 156 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001728.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001728.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001728.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001728.step4.timeout-reversal.json`
  - **TC-001729** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001729 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001729.step1.purchase.json` — 4 segments, 92 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001729.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-001729.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001729.step3.totals.json`
  - **TC-001730** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001730 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001730.step1.purchase.json` — 4 segments, 92 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001730.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001730.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001730.step3.totals.json`
  - **TC-001731** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001731 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001731.step1.purchase.json` — 4 segments, 56 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001731.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001731.step2.totals.json`
  - **TC-001733** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001733 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001733.json` — 3 segments, 39 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001734** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001734 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001734.json` — 3 segments, 39 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001735** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Credential on File — TC-001735 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001735.json` — 3 segments, 42 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001415** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001415 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001415.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001416** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001416 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001416.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001417** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001417 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001417.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001418** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001418 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001418.json` — 4 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001419** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001419 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001419.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001420** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001420 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001420.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001421** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001421.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001422** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001422 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001422.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001423** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001423 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001423.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001424** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001424 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001424.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001425** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001425 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001425.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001426** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001426 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001426.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001427** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001427 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001427.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001428** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001428 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001428.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001429** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001429 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001429.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001430** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001430 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001430.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001431** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001431 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001431.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001432** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001432 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001432.json` — 4 segments, 45 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001433** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001433 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001433.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001434** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001434 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001434.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001435** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001435 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-001435.json` — 4 segments, 41 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001436** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001436 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-001436.json` — 4 segments, 41 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001437** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001437.json` — 4 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001438** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001438 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001438.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001439** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001439 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001439.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001440** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001440 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001440.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001440.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-001440.step2.reversal.json`
  - **TC-001441** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001441 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001441.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001441.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001441.step2.timeout-reversal.json`
  - **TC-001442** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001442 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001442.step1.purchase.json` — 4 segments, 66 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001442.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-001442.step2.void.json`
  - **TC-001443** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001443 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001443.step1.purchase.json` — 4 segments, 66 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001443.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001443.step2.timeout-reversal.json`
  - **TC-001444** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001444 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001444.step1.purchase.json` — 4 segments, 77 elements (24 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001444.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-001444.step2.split-tender.json`
  - **TC-001445** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001445 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001445.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001445.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001445.step2.timeout-reversal.json`
  - **TC-001446** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001446 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001446.step1.purchase.json` — 4 segments, 120 elements (39 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001446.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001446.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001446.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001446.step4.timeout-reversal.json`
  - **TC-001447** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001447 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001447.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001447.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-001447.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001447.step3.totals.json`
  - **TC-001448** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001448 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001448.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001448.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001448.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001448.step3.totals.json`
  - **TC-001449** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001449 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001449.step1.purchase.json` — 5 segments, 56 elements (17 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001449.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001449.step2.totals.json`
  - **TC-001450** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001450 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001450.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001451** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001451 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001451.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001452** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001452 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001452.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001453** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001453 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001453.json` — 4 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001454** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001454 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001454.json` — 4 segments, 42 elements (15 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001455** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001455 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001455.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001456** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001456 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-001456.json` — 4 segments, 41 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001457** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-001457 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-001457.json` — 4 segments, 41 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002115** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-002115 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002115.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@MCC_5542** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002110** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-002110 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002110.json` — 5 segments, 51 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002031** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-002031 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002031.json` — 5 segments, 48 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002032** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-002032 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002032.json` — 5 segments, 48 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002033** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-002033 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-002033 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-002034** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-002034 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002034.step1.purchase.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002034.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002034.step2.timeout-reversal.json`
  - **TC-002035** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-002035 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002035.json` — 5 segments, 48 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002036** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip — TC-002036 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002036.json` — 5 segments, 51 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@UTILITIES-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001458** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001458 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001458.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001459** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001459 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001459.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001460** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001460 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001460.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001461** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001461.json` — 4 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001462** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001462.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001463** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001463 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001463.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001464** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001464 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001464.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001465** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001465 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001465.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001466** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001466 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001466.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001467** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001467 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001467.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001468** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001468 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001468.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001469** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001469 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001469.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001470** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001470 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001470.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001471** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001471 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001471.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001472** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001472 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001472.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001473** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001473 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001473.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001474** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001474 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001474.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001475** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001475 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001475.json` — 4 segments, 45 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001476** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001476 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001476.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001477** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001477.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001478** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001478 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-001478.json` — 4 segments, 41 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001479** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001479 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-001479.json` — 4 segments, 41 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001480** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001480 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001480.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001481** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001481 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001481.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001482** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001482 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001482.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001482.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-001482.step2.reversal.json`
  - **TC-001483** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001483 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001483.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001483.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001483.step2.timeout-reversal.json`
  - **TC-001484** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001484 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001484.step1.purchase.json` — 4 segments, 66 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001484.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-001484.step2.void.json`
  - **TC-001485** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001485 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001485.step1.purchase.json` — 4 segments, 66 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001485.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001485.step2.timeout-reversal.json`
  - **TC-001486** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001486 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001486.step1.purchase.json` — 4 segments, 77 elements (24 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001486.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-001486.step2.split-tender.json`
  - **TC-001487** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001487 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001487.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001487.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001487.step2.timeout-reversal.json`
  - **TC-001488** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001488 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001488.step1.purchase.json` — 4 segments, 120 elements (39 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001488.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001488.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001488.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001488.step4.timeout-reversal.json`
  - **TC-001489** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001489 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001489.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001489.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-001489.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001489.step3.totals.json`
  - **TC-001490** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001490.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001490.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001490.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001490.step3.totals.json`
  - **TC-001491** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001491.step1.purchase.json` — 5 segments, 56 elements (17 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001491.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001491.step2.totals.json`
  - **TC-001492** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001492 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001492.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001493** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001493 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001493.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001494** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001494 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001494.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001495** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001495 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001495.json` — 4 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001496** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001496 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001496.json` — 4 segments, 42 elements (15 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001497** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001497 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001497.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001498** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001498 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-001498.json` — 4 segments, 41 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001499** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-001499 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-001499.json` — 4 segments, 41 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002116** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-002116 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002116.json` — 4 segments, 32 elements (10 provisional, 0 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
  - **TC-002120** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-002120 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002120.json` — 4 segments, 35 elements (12 provisional, 0 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@MCC_5542** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002111** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-002111 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002111.json` — 5 segments, 51 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002037** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-002037 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002037.json` — 5 segments, 48 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002038** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-002038 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002038.json` — 5 segments, 48 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002039** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-002039 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-002039 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-002040** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-002040 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002040.step1.purchase.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002040.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002040.step2.timeout-reversal.json`
  - **TC-002041** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-002041 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002041.json` — 5 segments, 48 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002042** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip — TC-002042 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002042.json` — 5 segments, 51 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACTLESS@UTILITIES-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001652** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001652 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001652.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001654** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001654 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001654.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001655** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001655 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001655.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001656** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001656 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001656.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001657** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001657.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001659** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001659 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001659.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001660** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001660 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001660.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001661** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001661 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001661.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001662** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001662 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001662.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001668** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001668 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001668.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001669** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001669 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001669.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001670** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001670 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001670.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001671** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001671 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001671.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001672** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001672 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-001672.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001673** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001673 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-001673.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001674** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001674 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001674.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001675** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001675 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001675.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001675.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-001675.step2.reversal.json`
  - **TC-001676** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001676 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001676.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001676.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001676.step2.timeout-reversal.json`
  - **TC-001677** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001677 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001677.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001677.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-001677.step2.void.json`
  - **TC-001678** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001678 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001678.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001678.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001678.step2.timeout-reversal.json`
  - **TC-001679** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001679 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001679.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001679.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-001679.step2.split-tender.json`
  - **TC-001680** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001680 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001680.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001680.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001680.step2.timeout-reversal.json`
  - **TC-001681** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001681.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001681.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001681.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001681.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001681.step4.timeout-reversal.json`
  - **TC-001682** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001682 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001682.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001682.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-001682.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001682.step3.totals.json`
  - **TC-001683** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001683 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001683.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001683.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001683.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001683.step3.totals.json`
  - **TC-001684** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001684 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001684.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001684.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001684.step2.totals.json`
  - **TC-001687** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001687 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001687.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001688** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001688 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001688.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001689** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback — TC-001689 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001689.json` — 3 segments, 30 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001500** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001500 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001500.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001502** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001502 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001502.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001503** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001503 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001503.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001504** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001504 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001504.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001505** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001505.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001507** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001507 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001507.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001508** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001508 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001508.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001509** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001509.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001510** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001510 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001510.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001516** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001516 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001516.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001517** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001517.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001518** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001518 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001518.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001519** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001519 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001519.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001520** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001520 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001520.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001521** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001521 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-001521.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001522** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001522 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-001522.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001523** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001523 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001523.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001524** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001524 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001524.json` — 3 segments, 27 elements (9 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001525** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001525 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001525.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 138` (spec_derived, pNone)
  - **TC-001526** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001526 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001526.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001526.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-001526.step2.reversal.json`
  - **TC-001527** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001527 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001527.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001527.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001527.step2.timeout-reversal.json`
  - **TC-001528** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001528 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001528.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001528.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-001528.step2.void.json`
  - **TC-001529** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001529 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001529.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001529.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001529.step2.timeout-reversal.json`
  - **TC-001530** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001530.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001530.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-001530.step2.split-tender.json`
  - **TC-001531** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001531 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001531.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001531.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001531.step2.timeout-reversal.json`
  - **TC-001532** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001532 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001532.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001532.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001532.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001532.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001532.step4.timeout-reversal.json`
  - **TC-001533** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001533 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001533.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001533.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-001533.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001533.step3.totals.json`
  - **TC-001534** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001534 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001534.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001534.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001534.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001534.step3.totals.json`
  - **TC-001535** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001535 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001535.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001535.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001535.step2.totals.json`
  - **TC-001538** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001538 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001538.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001539** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001539 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001539.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001540** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001540 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001540.json` — 3 segments, 30 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001544** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001544.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001560** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001560 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001560.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001569** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-001569 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001569.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@MCC_5542** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002043** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-002043 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002043.json` — 4 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002045** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-002045 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-002045 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-002046** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-002046 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002046.step1.purchase.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002046.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002046.step2.timeout-reversal.json`
  - **TC-002048** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe — TC-002048 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002048.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MAGSTRIPE@UTILITIES-UNATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001611** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001611.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001613** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001613 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001613.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001614** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001614 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001614.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001615** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001615 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001615.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001616** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001616 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001616.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001618** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001618 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001618.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001619** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001619 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001619.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001620** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001620 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001620.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001621** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001621 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001621.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001627** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001627 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001627.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001628** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001628 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001628.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001629** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001629 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001629.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001630** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001630 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001630.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001631** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001631 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-001631.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001632** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001632 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-001632.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001633** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001633 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001633.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001634** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001634 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001634.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001634.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-001634.step2.reversal.json`
  - **TC-001635** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001635.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001635.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001635.step2.timeout-reversal.json`
  - **TC-001636** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001636 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001636.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001636.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-001636.step2.void.json`
  - **TC-001637** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001637 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001637.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001637.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001637.step2.timeout-reversal.json`
  - **TC-001638** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001638 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001638.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001638.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-001638.step2.split-tender.json`
  - **TC-001639** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001639 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001639.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001639.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001639.step2.timeout-reversal.json`
  - **TC-001640** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001640 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001640.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001640.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001640.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001640.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001640.step4.timeout-reversal.json`
  - **TC-001641** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001641 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001641.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001641.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-001641.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001641.step3.totals.json`
  - **TC-001642** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001642 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001642.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001642.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001642.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001642.step3.totals.json`
  - **TC-001643** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001643 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001643.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001643.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001643.step2.totals.json`
  - **TC-001646** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001646 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001646.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001647** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001647 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001647.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001648** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed — TC-001648 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001648.json` — 3 segments, 30 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001980** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Magnetic Stripe — TC-001980 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001980.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001981** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Magnetic Stripe — TC-001981 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001981.step1.return.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001981.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001981.step2.void-return.json`
  - **TC-001982** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Magnetic Stripe — TC-001982 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001982.step1.return.json` — 4 segments, 71 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001982.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001982.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001982.step3.totals.json`
  - **TC-001983** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Magnetic Stripe — TC-001983 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001983.step1.return.json` — 4 segments, 44 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001983.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001983.step2.totals.json`
  - **TC-001984** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Magnetic Stripe — TC-001984 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001984.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002000** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Mobile Commerce Device — TC-002000 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002000.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002001** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Mobile Commerce Device — TC-002001 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002001.step1.return.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-002001.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-002001.step2.void-return.json`
  - **TC-002002** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Mobile Commerce Device — TC-002002 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002002.step1.return.json` — 4 segments, 71 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-002002.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-002002.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002002.step3.totals.json`
  - **TC-002003** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Mobile Commerce Device — TC-002003 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002003.step1.return.json` — 4 segments, 44 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-002003.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002003.step2.totals.json`
  - **TC-002004** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Mobile Commerce Device — TC-002004 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002004.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-CREDENTIAL_ON_FILE** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001995** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Credential on File — TC-001995 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001995.json` — 3 segments, 39 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001996** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Credential on File — TC-001996 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001996.step1.return.json` — 3 segments, 78 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001996.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001996.step2.void-return.json`
  - **TC-001997** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Credential on File — TC-001997 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001997.step1.return.json` — 4 segments, 95 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001997.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001997.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001997.step3.totals.json`
  - **TC-001998** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Credential on File — TC-001998 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001998.step1.return.json` — 4 segments, 56 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001998.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001998.step2.totals.json`
  - **TC-001999** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Credential on File — TC-001999 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001999.json` — 3 segments, 39 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACT** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001963** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip — TC-001963 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001963.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001964** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip — TC-001964 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001964.step1.return.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001964.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001964.step2.void-return.json`
  - **TC-001965** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip — TC-001965 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001965.step1.return.json` — 5 segments, 83 elements (30 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001965.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001965.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001965.step3.totals.json`
  - **TC-001966** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip — TC-001966 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001966.step1.return.json` — 5 segments, 56 elements (21 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001966.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001966.step2.totals.json`
  - **TC-001967** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip — TC-001967 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001967.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001968** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip — TC-001968 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001968.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002119** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip — TC-002119 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002119.json` — 4 segments, 33 elements (11 provisional, 0 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.LocalDateandLocalTime = 00000000000` (deliberate_violation, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001969** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip — TC-001969 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001969.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001970** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip — TC-001970 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001970.step1.return.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001970.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001970.step2.void-return.json`
  - **TC-001971** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip — TC-001971 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001971.step1.return.json` — 5 segments, 83 elements (30 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001971.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001971.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001971.step3.totals.json`
  - **TC-001972** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip — TC-001972 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001972.step1.return.json` — 5 segments, 56 elements (21 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001972.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001972.step2.totals.json`
  - **TC-001973** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip — TC-001973 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001973.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001974** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip — TC-001974 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001974.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002113** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip — TC-002113 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002113.json` — 4 segments, 32 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.AccountNumber = AAAAAAAAAAAAAAAAAAAAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_FALLBACK** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001990** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Chip Fallback — TC-001990 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001990.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001991** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Chip Fallback — TC-001991 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001991.step1.return.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001991.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001991.step2.void-return.json`
  - **TC-001992** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Chip Fallback — TC-001992 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001992.step1.return.json` — 4 segments, 71 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001992.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001992.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001992.step3.totals.json`
  - **TC-001993** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Chip Fallback — TC-001993 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001993.step1.return.json` — 4 segments, 44 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001993.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001993.step2.totals.json`
  - **TC-001994** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Chip Fallback — TC-001994 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001994.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-MAGSTRIPE** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001975** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Magnetic Stripe — TC-001975 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001975.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001976** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Magnetic Stripe — TC-001976 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001976.step1.return.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001976.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001976.step2.void-return.json`
  - **TC-001977** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Magnetic Stripe — TC-001977 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001977.step1.return.json` — 4 segments, 71 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001977.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001977.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001977.step3.totals.json`
  - **TC-001978** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Magnetic Stripe — TC-001978 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001978.step1.return.json` — 4 segments, 44 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001978.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001978.step2.totals.json`
  - **TC-001979** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Magnetic Stripe — TC-001979 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001979.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-MANUAL** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001985** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed — TC-001985 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001985.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001986** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed — TC-001986 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001986.step1.return.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001986.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001986.step2.void-return.json`
  - **TC-001987** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed — TC-001987 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001987.step1.return.json` — 4 segments, 71 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001987.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001987.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001987.step3.totals.json`
  - **TC-001988** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed — TC-001988 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001988.step1.return.json` — 4 segments, 44 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001988.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001988.step2.totals.json`
  - **TC-001989** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed — TC-001989 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001989.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002114** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed — TC-002114 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002114.json` — 3 segments, 19 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 076` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MASTERCARD-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-001761`
- `TC-002033`
- `TC-002039`
- `TC-002045`
- `TC-002051`
- `TC-002057`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
