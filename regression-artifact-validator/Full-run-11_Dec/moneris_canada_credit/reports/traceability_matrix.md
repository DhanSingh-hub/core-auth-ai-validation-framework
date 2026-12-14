# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-ab21d9e8c3` · Filter `full-atl105` · Selection `{"network": ["MONERIS_CANADA"], "platform": ["BUYPASS"], "program": ["CREDIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:27:06.097881+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:27:08.145229+00:00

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
| Total scenarios / test cases | 225 / 432 |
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
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005910 |  | PASS | test_data/TD-TC-005910.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005911 |  | PASS | test_data/TD-TC-005911.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005912 |  | PASS | step 1: test_data/TD-TC-005912.step1.auth-only.json; step 2: test_data/TD-TC-005912.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005913 |  | PASS | step 1: test_data/TD-TC-005913.step1.auth-only.json; step 2: test_data/TD-TC-005913.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005914 |  | PASS | step 1: test_data/TD-TC-005914.step1.auth-only.json; step 2: test_data/TD-TC-005914.step2.completion.json; step 3: test_data/TD-TC-005914.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005915 |  | PASS | step 1: test_data/TD-TC-005915.step1.auth-only.json; step 2: test_data/TD-TC-005915.step2.completion.json; step 3: test_data/TD-TC-005915.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005916 |  | PASS | step 1: test_data/TD-TC-005916.step1.auth-only.json; step 2: test_data/TD-TC-005916.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005917 |  | PASS | step 1: test_data/TD-TC-005917.step1.auth-only.json; step 2: test_data/TD-TC-005917.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005918 |  | PASS | step 1: test_data/TD-TC-005918.step1.auth-only.json; step 2: test_data/TD-TC-005918.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005919 |  | PASS | step 1: test_data/TD-TC-005919.step1.auth-only.json; step 2: test_data/TD-TC-005919.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005920 |  | PASS | step 1: test_data/TD-TC-005920.step1.auth-only.json; step 2: test_data/TD-TC-005920.step2.cancellation.json; step 3: test_data/TD-TC-005920.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005921 |  | PASS | step 1: test_data/TD-TC-005921.step1.auth-only.json; step 2: test_data/TD-TC-005921.step2.cancellation.json; step 3: test_data/TD-TC-005921.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005922 |  | PASS | step 1: test_data/TD-TC-005922.step1.auth-only.json; step 2: test_data/TD-TC-005922.step2.completion.json; step 3: test_data/TD-TC-005922.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005923 |  | PASS | step 1: test_data/TD-TC-005923.step1.auth-only.json; step 2: test_data/TD-TC-005923.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005924 |  | PASS | step 1: test_data/TD-TC-005924.step1.auth-only.json; step 2: test_data/TD-TC-005924.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006112 |  | PASS | test_data/TD-TC-006112.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006113 |  | PASS | step 1: test_data/TD-TC-006113.step1.auth-only.json; step 2: test_data/TD-TC-006113.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006114 |  | PASS | step 1: test_data/TD-TC-006114.step1.auth-only.json; step 2: test_data/TD-TC-006114.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006115 |  | PASS | step 1: test_data/TD-TC-006115.step1.auth-only.json; step 2: test_data/TD-TC-006115.step2.completion.json; step 3: test_data/TD-TC-006115.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006116 |  | PASS | step 1: test_data/TD-TC-006116.step1.auth-only.json; step 2: test_data/TD-TC-006116.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006117 |  | PASS | step 1: test_data/TD-TC-006117.step1.auth-only.json; step 2: test_data/TD-TC-006117.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006118 |  | PASS | step 1: test_data/TD-TC-006118.step1.auth-only.json; step 2: test_data/TD-TC-006118.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006119 |  | PASS | step 1: test_data/TD-TC-006119.step1.auth-only.json; step 2: test_data/TD-TC-006119.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006120 |  | PASS | step 1: test_data/TD-TC-006120.step1.auth-only.json; step 2: test_data/TD-TC-006120.step2.cancellation.json; step 3: test_data/TD-TC-006120.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005958 |  | PASS | test_data/TD-TC-005958.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005959 |  | PASS | test_data/TD-TC-005959.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005960 |  | PASS | step 1: test_data/TD-TC-005960.step1.auth-only.json; step 2: test_data/TD-TC-005960.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005961 |  | PASS | step 1: test_data/TD-TC-005961.step1.auth-only.json; step 2: test_data/TD-TC-005961.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005962 |  | PASS | step 1: test_data/TD-TC-005962.step1.auth-only.json; step 2: test_data/TD-TC-005962.step2.completion.json; step 3: test_data/TD-TC-005962.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005963 |  | PASS | step 1: test_data/TD-TC-005963.step1.auth-only.json; step 2: test_data/TD-TC-005963.step2.completion.json; step 3: test_data/TD-TC-005963.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005964 |  | PASS | step 1: test_data/TD-TC-005964.step1.auth-only.json; step 2: test_data/TD-TC-005964.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005965 |  | PASS | step 1: test_data/TD-TC-005965.step1.auth-only.json; step 2: test_data/TD-TC-005965.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005966 |  | PASS | step 1: test_data/TD-TC-005966.step1.auth-only.json; step 2: test_data/TD-TC-005966.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005967 |  | PASS | step 1: test_data/TD-TC-005967.step1.auth-only.json; step 2: test_data/TD-TC-005967.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005968 |  | PASS | step 1: test_data/TD-TC-005968.step1.auth-only.json; step 2: test_data/TD-TC-005968.step2.cancellation.json; step 3: test_data/TD-TC-005968.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005969 |  | PASS | step 1: test_data/TD-TC-005969.step1.auth-only.json; step 2: test_data/TD-TC-005969.step2.cancellation.json; step 3: test_data/TD-TC-005969.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005970 |  | PASS | step 1: test_data/TD-TC-005970.step1.auth-only.json; step 2: test_data/TD-TC-005970.step2.completion.json; step 3: test_data/TD-TC-005970.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005971 |  | PASS | step 1: test_data/TD-TC-005971.step1.auth-only.json; step 2: test_data/TD-TC-005971.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005972 |  | PASS | step 1: test_data/TD-TC-005972.step1.auth-only.json; step 2: test_data/TD-TC-005972.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005973 |  | PASS | test_data/TD-TC-005973.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006121 |  | PASS | test_data/TD-TC-006121.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006122 |  | PASS | step 1: test_data/TD-TC-006122.step1.auth-only.json; step 2: test_data/TD-TC-006122.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006123 |  | PASS | step 1: test_data/TD-TC-006123.step1.auth-only.json; step 2: test_data/TD-TC-006123.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006124 |  | PASS | step 1: test_data/TD-TC-006124.step1.auth-only.json; step 2: test_data/TD-TC-006124.step2.completion.json; step 3: test_data/TD-TC-006124.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006125 |  | PASS | step 1: test_data/TD-TC-006125.step1.auth-only.json; step 2: test_data/TD-TC-006125.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006126 |  | PASS | step 1: test_data/TD-TC-006126.step1.auth-only.json; step 2: test_data/TD-TC-006126.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006127 |  | PASS | step 1: test_data/TD-TC-006127.step1.auth-only.json; step 2: test_data/TD-TC-006127.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006128 |  | PASS | step 1: test_data/TD-TC-006128.step1.auth-only.json; step 2: test_data/TD-TC-006128.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006129 |  | PASS | step 1: test_data/TD-TC-006129.step1.auth-only.json; step 2: test_data/TD-TC-006129.step2.cancellation.json; step 3: test_data/TD-TC-006129.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-005856 |  | PASS | test_data/TD-TC-005856.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-005857 |  | PASS | test_data/TD-TC-005857.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-005858 |  | PASS | step 1: test_data/TD-TC-005858.step1.auth-only.json; step 2: test_data/TD-TC-005858.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-005859 |  | PASS | step 1: test_data/TD-TC-005859.step1.auth-only.json; step 2: test_data/TD-TC-005859.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-005860 |  | PASS | step 1: test_data/TD-TC-005860.step1.auth-only.json; step 2: test_data/TD-TC-005860.step2.completion.json; step 3: test_data/TD-TC-005860.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-005861 |  | PASS | step 1: test_data/TD-TC-005861.step1.auth-only.json; step 2: test_data/TD-TC-005861.step2.completion.json; step 3: test_data/TD-TC-005861.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-005862 |  | PASS | step 1: test_data/TD-TC-005862.step1.auth-only.json; step 2: test_data/TD-TC-005862.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-005863 |  | PASS | step 1: test_data/TD-TC-005863.step1.auth-only.json; step 2: test_data/TD-TC-005863.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-005864 |  | PASS | step 1: test_data/TD-TC-005864.step1.auth-only.json; step 2: test_data/TD-TC-005864.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-005865 |  | PASS | step 1: test_data/TD-TC-005865.step1.auth-only.json; step 2: test_data/TD-TC-005865.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-005866 |  | PASS | step 1: test_data/TD-TC-005866.step1.auth-only.json; step 2: test_data/TD-TC-005866.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-005867 |  | PASS | step 1: test_data/TD-TC-005867.step1.auth-only.json; step 2: test_data/TD-TC-005867.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-005868 |  | PASS | step 1: test_data/TD-TC-005868.step1.auth-only.json; step 2: test_data/TD-TC-005868.step2.cancellation.json; step 3: test_data/TD-TC-005868.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-005869 |  | PASS | step 1: test_data/TD-TC-005869.step1.auth-only.json; step 2: test_data/TD-TC-005869.step2.cancellation.json; step 3: test_data/TD-TC-005869.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-005870 |  | PASS | step 1: test_data/TD-TC-005870.step1.auth-only.json; step 2: test_data/TD-TC-005870.step2.completion.json; step 3: test_data/TD-TC-005870.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-005871 |  | PASS | step 1: test_data/TD-TC-005871.step1.auth-only.json; step 2: test_data/TD-TC-005871.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-005872 |  | PASS | test_data/TD-TC-005872.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-005873 |  | PASS | step 1: test_data/TD-TC-005873.step1.auth-only.json; step 2: test_data/TD-TC-005873.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-006081 |  | PASS | test_data/TD-TC-006081.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-006082 |  | PASS | step 1: test_data/TD-TC-006082.step1.auth-only.json; step 2: test_data/TD-TC-006082.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-006083 |  | PASS | step 1: test_data/TD-TC-006083.step1.auth-only.json; step 2: test_data/TD-TC-006083.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-006084 |  | PASS | step 1: test_data/TD-TC-006084.step1.auth-only.json; step 2: test_data/TD-TC-006084.step2.completion.json; step 3: test_data/TD-TC-006084.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-006085 |  | PASS | step 1: test_data/TD-TC-006085.step1.auth-only.json; step 2: test_data/TD-TC-006085.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-006086 |  | PASS | step 1: test_data/TD-TC-006086.step1.auth-only.json; step 2: test_data/TD-TC-006086.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-006087 |  | PASS | step 1: test_data/TD-TC-006087.step1.auth-only.json; step 2: test_data/TD-TC-006087.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-006088 |  | PASS | step 1: test_data/TD-TC-006088.step1.auth-only.json; step 2: test_data/TD-TC-006088.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-006089 |  | PASS | step 1: test_data/TD-TC-006089.step1.auth-only.json; step 2: test_data/TD-TC-006089.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-006090 |  | PASS | step 1: test_data/TD-TC-006090.step1.auth-only.json; step 2: test_data/TD-TC-006090.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-006091 |  | PASS | step 1: test_data/TD-TC-006091.step1.auth-only.json; step 2: test_data/TD-TC-006091.step2.cancellation.json; step 3: test_data/TD-TC-006091.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-005875 |  | PASS | test_data/TD-TC-005875.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-005876 |  | PASS | test_data/TD-TC-005876.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-005877 |  | PASS | step 1: test_data/TD-TC-005877.step1.auth-only.json; step 2: test_data/TD-TC-005877.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-005878 |  | PASS | step 1: test_data/TD-TC-005878.step1.auth-only.json; step 2: test_data/TD-TC-005878.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-005879 |  | PASS | step 1: test_data/TD-TC-005879.step1.auth-only.json; step 2: test_data/TD-TC-005879.step2.completion.json; step 3: test_data/TD-TC-005879.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-005880 |  | PASS | step 1: test_data/TD-TC-005880.step1.auth-only.json; step 2: test_data/TD-TC-005880.step2.completion.json; step 3: test_data/TD-TC-005880.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-005881 |  | PASS | step 1: test_data/TD-TC-005881.step1.auth-only.json; step 2: test_data/TD-TC-005881.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-005882 |  | PASS | step 1: test_data/TD-TC-005882.step1.auth-only.json; step 2: test_data/TD-TC-005882.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-005883 |  | PASS | step 1: test_data/TD-TC-005883.step1.auth-only.json; step 2: test_data/TD-TC-005883.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-005884 |  | PASS | step 1: test_data/TD-TC-005884.step1.auth-only.json; step 2: test_data/TD-TC-005884.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-005885 |  | PASS | step 1: test_data/TD-TC-005885.step1.auth-only.json; step 2: test_data/TD-TC-005885.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-005886 |  | PASS | step 1: test_data/TD-TC-005886.step1.auth-only.json; step 2: test_data/TD-TC-005886.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-005887 |  | PASS | step 1: test_data/TD-TC-005887.step1.auth-only.json; step 2: test_data/TD-TC-005887.step2.cancellation.json; step 3: test_data/TD-TC-005887.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-005888 |  | PASS | step 1: test_data/TD-TC-005888.step1.auth-only.json; step 2: test_data/TD-TC-005888.step2.cancellation.json; step 3: test_data/TD-TC-005888.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-005889 |  | PASS | step 1: test_data/TD-TC-005889.step1.auth-only.json; step 2: test_data/TD-TC-005889.step2.completion.json; step 3: test_data/TD-TC-005889.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-005890 |  | PASS | step 1: test_data/TD-TC-005890.step1.auth-only.json; step 2: test_data/TD-TC-005890.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-005891 |  | PASS | test_data/TD-TC-005891.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-005892 |  | PASS | step 1: test_data/TD-TC-005892.step1.auth-only.json; step 2: test_data/TD-TC-005892.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-006132 |  | PASS | test_data/TD-TC-006132.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-006138 |  | PASS | test_data/TD-TC-006138.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-006092 |  | PASS | test_data/TD-TC-006092.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-006093 |  | PASS | step 1: test_data/TD-TC-006093.step1.auth-only.json; step 2: test_data/TD-TC-006093.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-006094 |  | PASS | step 1: test_data/TD-TC-006094.step1.auth-only.json; step 2: test_data/TD-TC-006094.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-006095 |  | PASS | step 1: test_data/TD-TC-006095.step1.auth-only.json; step 2: test_data/TD-TC-006095.step2.completion.json; step 3: test_data/TD-TC-006095.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-006096 |  | PASS | step 1: test_data/TD-TC-006096.step1.auth-only.json; step 2: test_data/TD-TC-006096.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-006097 |  | PASS | step 1: test_data/TD-TC-006097.step1.auth-only.json; step 2: test_data/TD-TC-006097.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-006098 |  | PASS | step 1: test_data/TD-TC-006098.step1.auth-only.json; step 2: test_data/TD-TC-006098.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-006099 |  | PASS | step 1: test_data/TD-TC-006099.step1.auth-only.json; step 2: test_data/TD-TC-006099.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-006100 |  | PASS | step 1: test_data/TD-TC-006100.step1.auth-only.json; step 2: test_data/TD-TC-006100.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-006101 |  | PASS | step 1: test_data/TD-TC-006101.step1.auth-only.json; step 2: test_data/TD-TC-006101.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-006102 |  | PASS | step 1: test_data/TD-TC-006102.step1.auth-only.json; step 2: test_data/TD-TC-006102.step2.cancellation.json; step 3: test_data/TD-TC-006102.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005942 |  | PASS | test_data/TD-TC-005942.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005943 |  | PASS | test_data/TD-TC-005943.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005944 |  | PASS | step 1: test_data/TD-TC-005944.step1.auth-only.json; step 2: test_data/TD-TC-005944.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005945 |  | PASS | step 1: test_data/TD-TC-005945.step1.auth-only.json; step 2: test_data/TD-TC-005945.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005946 |  | PASS | step 1: test_data/TD-TC-005946.step1.auth-only.json; step 2: test_data/TD-TC-005946.step2.completion.json; step 3: test_data/TD-TC-005946.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005947 |  | PASS | step 1: test_data/TD-TC-005947.step1.auth-only.json; step 2: test_data/TD-TC-005947.step2.completion.json; step 3: test_data/TD-TC-005947.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005948 |  | PASS | step 1: test_data/TD-TC-005948.step1.auth-only.json; step 2: test_data/TD-TC-005948.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005949 |  | PASS | step 1: test_data/TD-TC-005949.step1.auth-only.json; step 2: test_data/TD-TC-005949.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005950 |  | PASS | step 1: test_data/TD-TC-005950.step1.auth-only.json; step 2: test_data/TD-TC-005950.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005951 |  | PASS | step 1: test_data/TD-TC-005951.step1.auth-only.json; step 2: test_data/TD-TC-005951.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005952 |  | PASS | step 1: test_data/TD-TC-005952.step1.auth-only.json; step 2: test_data/TD-TC-005952.step2.cancellation.json; step 3: test_data/TD-TC-005952.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005953 |  | PASS | step 1: test_data/TD-TC-005953.step1.auth-only.json; step 2: test_data/TD-TC-005953.step2.cancellation.json; step 3: test_data/TD-TC-005953.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005954 |  | PASS | step 1: test_data/TD-TC-005954.step1.auth-only.json; step 2: test_data/TD-TC-005954.step2.completion.json; step 3: test_data/TD-TC-005954.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005955 |  | PASS | step 1: test_data/TD-TC-005955.step1.auth-only.json; step 2: test_data/TD-TC-005955.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-005956 |  | PASS | step 1: test_data/TD-TC-005956.step1.auth-only.json; step 2: test_data/TD-TC-005956.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005894 |  | PASS | test_data/TD-TC-005894.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005895 |  | PASS | test_data/TD-TC-005895.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005896 |  | PASS | step 1: test_data/TD-TC-005896.step1.auth-only.json; step 2: test_data/TD-TC-005896.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005897 |  | PASS | step 1: test_data/TD-TC-005897.step1.auth-only.json; step 2: test_data/TD-TC-005897.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005898 |  | PASS | step 1: test_data/TD-TC-005898.step1.auth-only.json; step 2: test_data/TD-TC-005898.step2.completion.json; step 3: test_data/TD-TC-005898.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005899 |  | PASS | step 1: test_data/TD-TC-005899.step1.auth-only.json; step 2: test_data/TD-TC-005899.step2.completion.json; step 3: test_data/TD-TC-005899.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005900 |  | PASS | step 1: test_data/TD-TC-005900.step1.auth-only.json; step 2: test_data/TD-TC-005900.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005901 |  | PASS | step 1: test_data/TD-TC-005901.step1.auth-only.json; step 2: test_data/TD-TC-005901.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005902 |  | PASS | step 1: test_data/TD-TC-005902.step1.auth-only.json; step 2: test_data/TD-TC-005902.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005903 |  | PASS | step 1: test_data/TD-TC-005903.step1.auth-only.json; step 2: test_data/TD-TC-005903.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005904 |  | PASS | step 1: test_data/TD-TC-005904.step1.auth-only.json; step 2: test_data/TD-TC-005904.step2.cancellation.json; step 3: test_data/TD-TC-005904.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005905 |  | PASS | step 1: test_data/TD-TC-005905.step1.auth-only.json; step 2: test_data/TD-TC-005905.step2.cancellation.json; step 3: test_data/TD-TC-005905.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005906 |  | PASS | step 1: test_data/TD-TC-005906.step1.auth-only.json; step 2: test_data/TD-TC-005906.step2.completion.json; step 3: test_data/TD-TC-005906.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005907 |  | PASS | step 1: test_data/TD-TC-005907.step1.auth-only.json; step 2: test_data/TD-TC-005907.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005908 |  | PASS | step 1: test_data/TD-TC-005908.step1.auth-only.json; step 2: test_data/TD-TC-005908.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006103 |  | PASS | test_data/TD-TC-006103.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006104 |  | PASS | step 1: test_data/TD-TC-006104.step1.auth-only.json; step 2: test_data/TD-TC-006104.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006105 |  | PASS | step 1: test_data/TD-TC-006105.step1.auth-only.json; step 2: test_data/TD-TC-006105.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006106 |  | PASS | step 1: test_data/TD-TC-006106.step1.auth-only.json; step 2: test_data/TD-TC-006106.step2.completion.json; step 3: test_data/TD-TC-006106.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006107 |  | PASS | step 1: test_data/TD-TC-006107.step1.auth-only.json; step 2: test_data/TD-TC-006107.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006108 |  | PASS | step 1: test_data/TD-TC-006108.step1.auth-only.json; step 2: test_data/TD-TC-006108.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006109 |  | PASS | step 1: test_data/TD-TC-006109.step1.auth-only.json; step 2: test_data/TD-TC-006109.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006110 |  | PASS | step 1: test_data/TD-TC-006110.step1.auth-only.json; step 2: test_data/TD-TC-006110.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006111 |  | PASS | step 1: test_data/TD-TC-006111.step1.auth-only.json; step 2: test_data/TD-TC-006111.step2.cancellation.json; step 3: test_data/TD-TC-006111.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-005926 |  | PASS | test_data/TD-TC-005926.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-005927 |  | PASS | test_data/TD-TC-005927.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-005928 |  | PASS | step 1: test_data/TD-TC-005928.step1.auth-only.json; step 2: test_data/TD-TC-005928.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-005929 |  | PASS | step 1: test_data/TD-TC-005929.step1.auth-only.json; step 2: test_data/TD-TC-005929.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-005930 |  | PASS | step 1: test_data/TD-TC-005930.step1.auth-only.json; step 2: test_data/TD-TC-005930.step2.completion.json; step 3: test_data/TD-TC-005930.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-005931 |  | PASS | step 1: test_data/TD-TC-005931.step1.auth-only.json; step 2: test_data/TD-TC-005931.step2.completion.json; step 3: test_data/TD-TC-005931.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-005932 |  | PASS | step 1: test_data/TD-TC-005932.step1.auth-only.json; step 2: test_data/TD-TC-005932.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-005933 |  | PASS | step 1: test_data/TD-TC-005933.step1.auth-only.json; step 2: test_data/TD-TC-005933.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-005934 |  | PASS | step 1: test_data/TD-TC-005934.step1.auth-only.json; step 2: test_data/TD-TC-005934.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-005935 |  | PASS | step 1: test_data/TD-TC-005935.step1.auth-only.json; step 2: test_data/TD-TC-005935.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-005936 |  | PASS | step 1: test_data/TD-TC-005936.step1.auth-only.json; step 2: test_data/TD-TC-005936.step2.cancellation.json; step 3: test_data/TD-TC-005936.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-005937 |  | PASS | step 1: test_data/TD-TC-005937.step1.auth-only.json; step 2: test_data/TD-TC-005937.step2.cancellation.json; step 3: test_data/TD-TC-005937.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-005938 |  | PASS | step 1: test_data/TD-TC-005938.step1.auth-only.json; step 2: test_data/TD-TC-005938.step2.completion.json; step 3: test_data/TD-TC-005938.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-005939 |  | PASS | step 1: test_data/TD-TC-005939.step1.auth-only.json; step 2: test_data/TD-TC-005939.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL | business_scenario | request | TC-005940 |  | PASS | step 1: test_data/TD-TC-005940.step1.auth-only.json; step 2: test_data/TD-TC-005940.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006039 |  | PASS | test_data/TD-TC-006039.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006040 |  | PASS | step 1: test_data/TD-TC-006040.step1.balance-inquiry.json; step 2: test_data/TD-TC-006040.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-006048 |  | PASS | test_data/TD-TC-006048.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-006049 |  | PASS | step 1: test_data/TD-TC-006049.step1.balance-inquiry.json; step 2: test_data/TD-TC-006049.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-006050 |  | PASS | test_data/TD-TC-006050.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-006028 |  | PASS | test_data/TD-TC-006028.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-006029 |  | PASS | step 1: test_data/TD-TC-006029.step1.balance-inquiry.json; step 2: test_data/TD-TC-006029.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-006030 |  | PASS | test_data/TD-TC-006030.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-006032 |  | PASS | test_data/TD-TC-006032.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-006033 |  | PASS | step 1: test_data/TD-TC-006033.step1.balance-inquiry.json; step 2: test_data/TD-TC-006033.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-006034 |  | PASS | test_data/TD-TC-006034.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-006136 |  | PASS | test_data/TD-TC-006136.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-006045 |  | PASS | test_data/TD-TC-006045.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-006046 |  | PASS | step 1: test_data/TD-TC-006046.step1.balance-inquiry.json; step 2: test_data/TD-TC-006046.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-006036 |  | PASS | test_data/TD-TC-006036.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-006037 |  | PASS | step 1: test_data/TD-TC-006037.step1.balance-inquiry.json; step 2: test_data/TD-TC-006037.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-006135 |  | PASS | test_data/TD-TC-006135.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-006042 |  | PASS | test_data/TD-TC-006042.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-006043 |  | PASS | step 1: test_data/TD-TC-006043.step1.balance-inquiry.json; step 2: test_data/TD-TC-006043.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-005974 |  | PASS | test_data/TD-TC-005974.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-005975 |  | PASS | test_data/TD-TC-005975.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-005976 |  | PASS | step 1: test_data/TD-TC-005976.step1.moto-auth-only.json; step 2: test_data/TD-TC-005976.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-005977 |  | PASS | step 1: test_data/TD-TC-005977.step1.moto-auth-only.json; step 2: test_data/TD-TC-005977.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-005978 |  | PASS | step 1: test_data/TD-TC-005978.step1.moto-auth-only.json; step 2: test_data/TD-TC-005978.step2.cancellation.json; step 3: test_data/TD-TC-005978.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-005979 |  | PASS | step 1: test_data/TD-TC-005979.step1.moto-auth-only.json; step 2: test_data/TD-TC-005979.step2.cancellation.json; step 3: test_data/TD-TC-005979.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-005980 |  | PASS | step 1: test_data/TD-TC-005980.step1.moto-auth-only.json; step 2: test_data/TD-TC-005980.step2.completion.json; step 3: test_data/TD-TC-005980.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-005981 |  | PASS | step 1: test_data/TD-TC-005981.step1.moto-auth-only.json; step 2: test_data/TD-TC-005981.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-005982 |  | PASS | step 1: test_data/TD-TC-005982.step1.moto-auth-only.json; step 2: test_data/TD-TC-005982.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-005984 |  | PASS | test_data/TD-TC-005984.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-005985 |  | PASS | test_data/TD-TC-005985.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-005986 |  | PASS | test_data/TD-TC-005986.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-005987 |  | PASS | test_data/TD-TC-005987.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-005988 |  | PASS | test_data/TD-TC-005988.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-005989 |  | PASS | test_data/TD-TC-005989.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-005990 |  | PASS | test_data/TD-TC-005990.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-005846 |  | PASS | test_data/TD-TC-005846.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-005847 |  | PASS | step 1: test_data/TD-TC-005847.step1.moto-purchase.json; step 2: test_data/TD-TC-005847.step2.moto-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-005848 |  | PASS | step 1: test_data/TD-TC-005848.step1.moto-purchase.json; step 2: test_data/TD-TC-005848.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-005849 |  | PASS | step 1: test_data/TD-TC-005849.step1.moto-purchase.json; step 2: test_data/TD-TC-005849.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-005850 |  | PASS | step 1: test_data/TD-TC-005850.step1.moto-purchase.json; step 2: test_data/TD-TC-005850.step2.timeout-reversal.json; step 3: test_data/TD-TC-005850.step3.moto-purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-005851 |  | PASS | step 1: test_data/TD-TC-005851.step1.moto-purchase.json; step 2: test_data/TD-TC-005851.step2.moto-reversal.json; step 3: test_data/TD-TC-005851.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-005852 |  | PASS | step 1: test_data/TD-TC-005852.step1.moto-purchase.json; step 2: test_data/TD-TC-005852.step2.timeout-reversal.json; step 3: test_data/TD-TC-005852.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-005853 |  | PASS | step 1: test_data/TD-TC-005853.step1.moto-purchase.json; step 2: test_data/TD-TC-005853.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-005855 |  | PASS | test_data/TD-TC-005855.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005713 |  | PASS | test_data/TD-TC-005713.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005715 |  | PASS | test_data/TD-TC-005715.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005716 |  | PASS | test_data/TD-TC-005716.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005717 |  | PASS | test_data/TD-TC-005717.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005718 |  | PASS | test_data/TD-TC-005718.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005720 |  | PASS | test_data/TD-TC-005720.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005721 |  | PASS | test_data/TD-TC-005721.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005727 |  | PASS | test_data/TD-TC-005727.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005728 |  | PASS | test_data/TD-TC-005728.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005729 |  | PASS | test_data/TD-TC-005729.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005730 |  | PASS | test_data/TD-TC-005730.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005731 |  | PASS | step 1: test_data/TD-TC-005731.step1.purchase.json; step 2: test_data/TD-TC-005731.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005732 |  | PASS | step 1: test_data/TD-TC-005732.step1.purchase.json; step 2: test_data/TD-TC-005732.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005733 |  | PASS | step 1: test_data/TD-TC-005733.step1.purchase.json; step 2: test_data/TD-TC-005733.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005734 |  | PASS | step 1: test_data/TD-TC-005734.step1.purchase.json; step 2: test_data/TD-TC-005734.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005735 |  | PASS | step 1: test_data/TD-TC-005735.step1.purchase.json; step 2: test_data/TD-TC-005735.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005736 |  | PASS | step 1: test_data/TD-TC-005736.step1.purchase.json; step 2: test_data/TD-TC-005736.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005737 |  | PASS | step 1: test_data/TD-TC-005737.step1.purchase.json; step 2: test_data/TD-TC-005737.step2.timeout-reversal.json; step 3: test_data/TD-TC-005737.step3.timeout-reversal.json; step 4: test_data/TD-TC-005737.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005738 |  | PASS | step 1: test_data/TD-TC-005738.step1.purchase.json; step 2: test_data/TD-TC-005738.step2.reversal.json; step 3: test_data/TD-TC-005738.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005739 |  | PASS | step 1: test_data/TD-TC-005739.step1.purchase.json; step 2: test_data/TD-TC-005739.step2.timeout-reversal.json; step 3: test_data/TD-TC-005739.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005740 |  | PASS | step 1: test_data/TD-TC-005740.step1.purchase.json; step 2: test_data/TD-TC-005740.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005743 |  | PASS | test_data/TD-TC-005743.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005745 |  | PASS | test_data/TD-TC-005745.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006069 |  | PASS | test_data/TD-TC-006069.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006071 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006072 |  | PASS | step 1: test_data/TD-TC-006072.step1.purchase.json; step 2: test_data/TD-TC-006072.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006074 |  | PASS | test_data/TD-TC-006074.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005812 |  | PASS | test_data/TD-TC-005812.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005814 |  | PASS | test_data/TD-TC-005814.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005815 |  | PASS | test_data/TD-TC-005815.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005816 |  | PASS | test_data/TD-TC-005816.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005817 |  | PASS | test_data/TD-TC-005817.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005819 |  | PASS | test_data/TD-TC-005819.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005820 |  | PASS | test_data/TD-TC-005820.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005826 |  | PASS | test_data/TD-TC-005826.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005827 |  | PASS | test_data/TD-TC-005827.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005828 |  | PASS | test_data/TD-TC-005828.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005829 |  | PASS | test_data/TD-TC-005829.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005830 |  | PASS | test_data/TD-TC-005830.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005831 |  | PASS | step 1: test_data/TD-TC-005831.step1.purchase.json; step 2: test_data/TD-TC-005831.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005832 |  | PASS | step 1: test_data/TD-TC-005832.step1.purchase.json; step 2: test_data/TD-TC-005832.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005833 |  | PASS | step 1: test_data/TD-TC-005833.step1.purchase.json; step 2: test_data/TD-TC-005833.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005834 |  | PASS | step 1: test_data/TD-TC-005834.step1.purchase.json; step 2: test_data/TD-TC-005834.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005835 |  | PASS | step 1: test_data/TD-TC-005835.step1.purchase.json; step 2: test_data/TD-TC-005835.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005836 |  | PASS | step 1: test_data/TD-TC-005836.step1.purchase.json; step 2: test_data/TD-TC-005836.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005837 |  | PASS | step 1: test_data/TD-TC-005837.step1.purchase.json; step 2: test_data/TD-TC-005837.step2.timeout-reversal.json; step 3: test_data/TD-TC-005837.step3.timeout-reversal.json; step 4: test_data/TD-TC-005837.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005838 |  | PASS | step 1: test_data/TD-TC-005838.step1.purchase.json; step 2: test_data/TD-TC-005838.step2.reversal.json; step 3: test_data/TD-TC-005838.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005839 |  | PASS | step 1: test_data/TD-TC-005839.step1.purchase.json; step 2: test_data/TD-TC-005839.step2.timeout-reversal.json; step 3: test_data/TD-TC-005839.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005840 |  | PASS | step 1: test_data/TD-TC-005840.step1.purchase.json; step 2: test_data/TD-TC-005840.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005842 |  | PASS | test_data/TD-TC-005842.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005843 |  | PASS | test_data/TD-TC-005843.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005845 |  | PASS | test_data/TD-TC-005845.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006075 |  | PASS | test_data/TD-TC-006075.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006077 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006078 |  | PASS | step 1: test_data/TD-TC-006078.step1.purchase.json; step 2: test_data/TD-TC-006078.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006080 |  | PASS | test_data/TD-TC-006080.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005607 |  | PASS | test_data/TD-TC-005607.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005609 |  | PASS | test_data/TD-TC-005609.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005610 |  | PASS | test_data/TD-TC-005610.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005611 |  | PASS | test_data/TD-TC-005611.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005612 |  | PASS | test_data/TD-TC-005612.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005614 |  | PASS | test_data/TD-TC-005614.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005615 |  | PASS | test_data/TD-TC-005615.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005621 |  | PASS | test_data/TD-TC-005621.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005622 |  | PASS | test_data/TD-TC-005622.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005623 |  | PASS | test_data/TD-TC-005623.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005624 |  | PASS | test_data/TD-TC-005624.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005626 |  | PASS | test_data/TD-TC-005626.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005627 |  | PASS | step 1: test_data/TD-TC-005627.step1.purchase.json; step 2: test_data/TD-TC-005627.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005628 |  | PASS | step 1: test_data/TD-TC-005628.step1.purchase.json; step 2: test_data/TD-TC-005628.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005629 |  | PASS | step 1: test_data/TD-TC-005629.step1.purchase.json; step 2: test_data/TD-TC-005629.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005630 |  | PASS | step 1: test_data/TD-TC-005630.step1.purchase.json; step 2: test_data/TD-TC-005630.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005631 |  | PASS | step 1: test_data/TD-TC-005631.step1.purchase.json; step 2: test_data/TD-TC-005631.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005632 |  | PASS | step 1: test_data/TD-TC-005632.step1.purchase.json; step 2: test_data/TD-TC-005632.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005633 |  | PASS | step 1: test_data/TD-TC-005633.step1.purchase.json; step 2: test_data/TD-TC-005633.step2.timeout-reversal.json; step 3: test_data/TD-TC-005633.step3.timeout-reversal.json; step 4: test_data/TD-TC-005633.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005634 |  | PASS | step 1: test_data/TD-TC-005634.step1.purchase.json; step 2: test_data/TD-TC-005634.step2.reversal.json; step 3: test_data/TD-TC-005634.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005635 |  | PASS | step 1: test_data/TD-TC-005635.step1.purchase.json; step 2: test_data/TD-TC-005635.step2.timeout-reversal.json; step 3: test_data/TD-TC-005635.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005636 |  | PASS | step 1: test_data/TD-TC-005636.step1.purchase.json; step 2: test_data/TD-TC-005636.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005639 |  | PASS | test_data/TD-TC-005639.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-005641 |  | PASS | test_data/TD-TC-005641.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-006137 |  | PASS | test_data/TD-TC-006137.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@MCC_5542 | business_scenario | request | TC-006130 |  | PASS | test_data/TD-TC-006130.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-006051 |  | PASS | test_data/TD-TC-006051.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-006053 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-006054 |  | PASS | step 1: test_data/TD-TC-006054.step1.purchase.json; step 2: test_data/TD-TC-006054.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-006056 |  | PASS | test_data/TD-TC-006056.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005642 |  | PASS | test_data/TD-TC-005642.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005644 |  | PASS | test_data/TD-TC-005644.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005645 |  | PASS | test_data/TD-TC-005645.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005646 |  | PASS | test_data/TD-TC-005646.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005647 |  | PASS | test_data/TD-TC-005647.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005649 |  | PASS | test_data/TD-TC-005649.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005650 |  | PASS | test_data/TD-TC-005650.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005656 |  | PASS | test_data/TD-TC-005656.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005657 |  | PASS | test_data/TD-TC-005657.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005658 |  | PASS | test_data/TD-TC-005658.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005660 |  | PASS | test_data/TD-TC-005660.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005661 |  | PASS | step 1: test_data/TD-TC-005661.step1.purchase.json; step 2: test_data/TD-TC-005661.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005662 |  | PASS | step 1: test_data/TD-TC-005662.step1.purchase.json; step 2: test_data/TD-TC-005662.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005663 |  | PASS | step 1: test_data/TD-TC-005663.step1.purchase.json; step 2: test_data/TD-TC-005663.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005664 |  | PASS | step 1: test_data/TD-TC-005664.step1.purchase.json; step 2: test_data/TD-TC-005664.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005665 |  | PASS | step 1: test_data/TD-TC-005665.step1.purchase.json; step 2: test_data/TD-TC-005665.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005666 |  | PASS | step 1: test_data/TD-TC-005666.step1.purchase.json; step 2: test_data/TD-TC-005666.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005667 |  | PASS | step 1: test_data/TD-TC-005667.step1.purchase.json; step 2: test_data/TD-TC-005667.step2.timeout-reversal.json; step 3: test_data/TD-TC-005667.step3.timeout-reversal.json; step 4: test_data/TD-TC-005667.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005668 |  | PASS | step 1: test_data/TD-TC-005668.step1.purchase.json; step 2: test_data/TD-TC-005668.step2.reversal.json; step 3: test_data/TD-TC-005668.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005669 |  | PASS | step 1: test_data/TD-TC-005669.step1.purchase.json; step 2: test_data/TD-TC-005669.step2.timeout-reversal.json; step 3: test_data/TD-TC-005669.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005670 |  | PASS | step 1: test_data/TD-TC-005670.step1.purchase.json; step 2: test_data/TD-TC-005670.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005673 |  | PASS | test_data/TD-TC-005673.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-005675 |  | PASS | test_data/TD-TC-005675.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-006134 |  | PASS | test_data/TD-TC-006134.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@MCC_5542 | business_scenario | request | TC-006131 |  | PASS | test_data/TD-TC-006131.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-006057 |  | PASS | test_data/TD-TC-006057.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-006059 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-006060 |  | PASS | step 1: test_data/TD-TC-006060.step1.purchase.json; step 2: test_data/TD-TC-006060.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-006062 |  | PASS | test_data/TD-TC-006062.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005779 |  | PASS | test_data/TD-TC-005779.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005781 |  | PASS | test_data/TD-TC-005781.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005782 |  | PASS | test_data/TD-TC-005782.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005783 |  | PASS | test_data/TD-TC-005783.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005784 |  | PASS | test_data/TD-TC-005784.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005786 |  | PASS | test_data/TD-TC-005786.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005787 |  | PASS | test_data/TD-TC-005787.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005793 |  | PASS | test_data/TD-TC-005793.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005794 |  | PASS | test_data/TD-TC-005794.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005795 |  | PASS | test_data/TD-TC-005795.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005796 |  | PASS | test_data/TD-TC-005796.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005797 |  | PASS | step 1: test_data/TD-TC-005797.step1.purchase.json; step 2: test_data/TD-TC-005797.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005798 |  | PASS | step 1: test_data/TD-TC-005798.step1.purchase.json; step 2: test_data/TD-TC-005798.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005799 |  | PASS | step 1: test_data/TD-TC-005799.step1.purchase.json; step 2: test_data/TD-TC-005799.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005800 |  | PASS | step 1: test_data/TD-TC-005800.step1.purchase.json; step 2: test_data/TD-TC-005800.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005801 |  | PASS | step 1: test_data/TD-TC-005801.step1.purchase.json; step 2: test_data/TD-TC-005801.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005802 |  | PASS | step 1: test_data/TD-TC-005802.step1.purchase.json; step 2: test_data/TD-TC-005802.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005803 |  | PASS | step 1: test_data/TD-TC-005803.step1.purchase.json; step 2: test_data/TD-TC-005803.step2.timeout-reversal.json; step 3: test_data/TD-TC-005803.step3.timeout-reversal.json; step 4: test_data/TD-TC-005803.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005804 |  | PASS | step 1: test_data/TD-TC-005804.step1.purchase.json; step 2: test_data/TD-TC-005804.step2.reversal.json; step 3: test_data/TD-TC-005804.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005805 |  | PASS | step 1: test_data/TD-TC-005805.step1.purchase.json; step 2: test_data/TD-TC-005805.step2.timeout-reversal.json; step 3: test_data/TD-TC-005805.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005806 |  | PASS | step 1: test_data/TD-TC-005806.step1.purchase.json; step 2: test_data/TD-TC-005806.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005809 |  | PASS | test_data/TD-TC-005809.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-005811 |  | PASS | test_data/TD-TC-005811.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005676 |  | PASS | test_data/TD-TC-005676.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005678 |  | PASS | test_data/TD-TC-005678.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005679 |  | PASS | test_data/TD-TC-005679.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005680 |  | PASS | test_data/TD-TC-005680.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005681 |  | PASS | test_data/TD-TC-005681.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005683 |  | PASS | test_data/TD-TC-005683.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005684 |  | PASS | test_data/TD-TC-005684.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005690 |  | PASS | test_data/TD-TC-005690.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005691 |  | PASS | test_data/TD-TC-005691.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005692 |  | PASS | test_data/TD-TC-005692.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005693 |  | PASS | test_data/TD-TC-005693.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005694 |  | PASS | test_data/TD-TC-005694.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005695 |  | PASS | test_data/TD-TC-005695.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005696 |  | PASS | test_data/TD-TC-005696.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005697 |  | PASS | step 1: test_data/TD-TC-005697.step1.purchase.json; step 2: test_data/TD-TC-005697.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005698 |  | PASS | step 1: test_data/TD-TC-005698.step1.purchase.json; step 2: test_data/TD-TC-005698.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005699 |  | PASS | step 1: test_data/TD-TC-005699.step1.purchase.json; step 2: test_data/TD-TC-005699.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005700 |  | PASS | step 1: test_data/TD-TC-005700.step1.purchase.json; step 2: test_data/TD-TC-005700.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005701 |  | PASS | step 1: test_data/TD-TC-005701.step1.purchase.json; step 2: test_data/TD-TC-005701.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005702 |  | PASS | step 1: test_data/TD-TC-005702.step1.purchase.json; step 2: test_data/TD-TC-005702.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005703 |  | PASS | step 1: test_data/TD-TC-005703.step1.purchase.json; step 2: test_data/TD-TC-005703.step2.timeout-reversal.json; step 3: test_data/TD-TC-005703.step3.timeout-reversal.json; step 4: test_data/TD-TC-005703.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005704 |  | PASS | step 1: test_data/TD-TC-005704.step1.purchase.json; step 2: test_data/TD-TC-005704.step2.reversal.json; step 3: test_data/TD-TC-005704.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005705 |  | PASS | step 1: test_data/TD-TC-005705.step1.purchase.json; step 2: test_data/TD-TC-005705.step2.timeout-reversal.json; step 3: test_data/TD-TC-005705.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005706 |  | PASS | step 1: test_data/TD-TC-005706.step1.purchase.json; step 2: test_data/TD-TC-005706.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005709 |  | PASS | test_data/TD-TC-005709.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005711 |  | PASS | test_data/TD-TC-005711.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005712 |  | PASS | test_data/TD-TC-005712.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006063 |  | PASS | test_data/TD-TC-006063.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006065 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006066 |  | PASS | step 1: test_data/TD-TC-006066.step1.purchase.json; step 2: test_data/TD-TC-006066.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-006068 |  | PASS | test_data/TD-TC-006068.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL | business_scenario | request | TC-005746 |  | PASS | test_data/TD-TC-005746.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL | business_scenario | request | TC-005748 |  | PASS | test_data/TD-TC-005748.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL | business_scenario | request | TC-005749 |  | PASS | test_data/TD-TC-005749.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL | business_scenario | request | TC-005750 |  | PASS | test_data/TD-TC-005750.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL | business_scenario | request | TC-005751 |  | PASS | test_data/TD-TC-005751.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL | business_scenario | request | TC-005753 |  | PASS | test_data/TD-TC-005753.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL | business_scenario | request | TC-005754 |  | PASS | test_data/TD-TC-005754.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL | business_scenario | request | TC-005760 |  | PASS | test_data/TD-TC-005760.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL | business_scenario | request | TC-005761 |  | PASS | test_data/TD-TC-005761.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL | business_scenario | request | TC-005762 |  | PASS | test_data/TD-TC-005762.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL | business_scenario | request | TC-005763 |  | PASS | test_data/TD-TC-005763.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL | business_scenario | request | TC-005764 |  | PASS | step 1: test_data/TD-TC-005764.step1.purchase.json; step 2: test_data/TD-TC-005764.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL | business_scenario | request | TC-005765 |  | PASS | step 1: test_data/TD-TC-005765.step1.purchase.json; step 2: test_data/TD-TC-005765.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL | business_scenario | request | TC-005766 |  | PASS | step 1: test_data/TD-TC-005766.step1.purchase.json; step 2: test_data/TD-TC-005766.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL | business_scenario | request | TC-005767 |  | PASS | step 1: test_data/TD-TC-005767.step1.purchase.json; step 2: test_data/TD-TC-005767.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL | business_scenario | request | TC-005768 |  | PASS | step 1: test_data/TD-TC-005768.step1.purchase.json; step 2: test_data/TD-TC-005768.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL | business_scenario | request | TC-005769 |  | PASS | step 1: test_data/TD-TC-005769.step1.purchase.json; step 2: test_data/TD-TC-005769.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL | business_scenario | request | TC-005770 |  | PASS | step 1: test_data/TD-TC-005770.step1.purchase.json; step 2: test_data/TD-TC-005770.step2.timeout-reversal.json; step 3: test_data/TD-TC-005770.step3.timeout-reversal.json; step 4: test_data/TD-TC-005770.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL | business_scenario | request | TC-005771 |  | PASS | step 1: test_data/TD-TC-005771.step1.purchase.json; step 2: test_data/TD-TC-005771.step2.reversal.json; step 3: test_data/TD-TC-005771.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL | business_scenario | request | TC-005772 |  | PASS | step 1: test_data/TD-TC-005772.step1.purchase.json; step 2: test_data/TD-TC-005772.step2.timeout-reversal.json; step 3: test_data/TD-TC-005772.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL | business_scenario | request | TC-005773 |  | PASS | step 1: test_data/TD-TC-005773.step1.purchase.json; step 2: test_data/TD-TC-005773.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL | business_scenario | request | TC-005776 |  | PASS | test_data/TD-TC-005776.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL | business_scenario | request | TC-005778 |  | PASS | test_data/TD-TC-005778.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006008 |  | PASS | test_data/TD-TC-006008.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006009 |  | PASS | step 1: test_data/TD-TC-006009.step1.return.json; step 2: test_data/TD-TC-006009.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006010 |  | PASS | step 1: test_data/TD-TC-006010.step1.return.json; step 2: test_data/TD-TC-006010.step2.void-return.json; step 3: test_data/TD-TC-006010.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006011 |  | PASS | step 1: test_data/TD-TC-006011.step1.return.json; step 2: test_data/TD-TC-006011.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-006023 |  | PASS | test_data/TD-TC-006023.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-006024 |  | PASS | step 1: test_data/TD-TC-006024.step1.return.json; step 2: test_data/TD-TC-006024.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-006025 |  | PASS | step 1: test_data/TD-TC-006025.step1.return.json; step 2: test_data/TD-TC-006025.step2.void-return.json; step 3: test_data/TD-TC-006025.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-006026 |  | PASS | step 1: test_data/TD-TC-006026.step1.return.json; step 2: test_data/TD-TC-006026.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-006027 |  | PASS | test_data/TD-TC-006027.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACT | business_scenario | request | TC-005991 |  | PASS | test_data/TD-TC-005991.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACT | business_scenario | request | TC-005992 |  | PASS | step 1: test_data/TD-TC-005992.step1.return.json; step 2: test_data/TD-TC-005992.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACT | business_scenario | request | TC-005993 |  | PASS | step 1: test_data/TD-TC-005993.step1.return.json; step 2: test_data/TD-TC-005993.step2.void-return.json; step 3: test_data/TD-TC-005993.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACT | business_scenario | request | TC-005994 |  | PASS | step 1: test_data/TD-TC-005994.step1.return.json; step 2: test_data/TD-TC-005994.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACT | business_scenario | request | TC-005995 |  | PASS | test_data/TD-TC-005995.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACT | business_scenario | request | TC-006139 |  | PASS | test_data/TD-TC-006139.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-005997 |  | PASS | test_data/TD-TC-005997.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-005998 |  | PASS | step 1: test_data/TD-TC-005998.step1.return.json; step 2: test_data/TD-TC-005998.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-005999 |  | PASS | step 1: test_data/TD-TC-005999.step1.return.json; step 2: test_data/TD-TC-005999.step2.void-return.json; step 3: test_data/TD-TC-005999.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-006000 |  | PASS | step 1: test_data/TD-TC-006000.step1.return.json; step 2: test_data/TD-TC-006000.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-006001 |  | PASS | test_data/TD-TC-006001.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-006133 |  | PASS | test_data/TD-TC-006133.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_FALLBACK | business_scenario | request | TC-006018 |  | PASS | test_data/TD-TC-006018.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_FALLBACK | business_scenario | request | TC-006019 |  | PASS | step 1: test_data/TD-TC-006019.step1.return.json; step 2: test_data/TD-TC-006019.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_FALLBACK | business_scenario | request | TC-006020 |  | PASS | step 1: test_data/TD-TC-006020.step1.return.json; step 2: test_data/TD-TC-006020.step2.void-return.json; step 3: test_data/TD-TC-006020.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_FALLBACK | business_scenario | request | TC-006021 |  | PASS | step 1: test_data/TD-TC-006021.step1.return.json; step 2: test_data/TD-TC-006021.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MAGSTRIPE | business_scenario | request | TC-006003 |  | PASS | test_data/TD-TC-006003.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MAGSTRIPE | business_scenario | request | TC-006004 |  | PASS | step 1: test_data/TD-TC-006004.step1.return.json; step 2: test_data/TD-TC-006004.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MAGSTRIPE | business_scenario | request | TC-006005 |  | PASS | step 1: test_data/TD-TC-006005.step1.return.json; step 2: test_data/TD-TC-006005.step2.void-return.json; step 3: test_data/TD-TC-006005.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MAGSTRIPE | business_scenario | request | TC-006006 |  | PASS | step 1: test_data/TD-TC-006006.step1.return.json; step 2: test_data/TD-TC-006006.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MANUAL | business_scenario | request | TC-006013 |  | PASS | test_data/TD-TC-006013.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MANUAL | business_scenario | request | TC-006014 |  | PASS | step 1: test_data/TD-TC-006014.step1.return.json; step 2: test_data/TD-TC-006014.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MANUAL | business_scenario | request | TC-006015 |  | PASS | step 1: test_data/TD-TC-006015.step1.return.json; step 2: test_data/TD-TC-006015.step2.void-return.json; step 3: test_data/TD-TC-006015.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MANUAL | business_scenario | request | TC-006016 |  | PASS | step 1: test_data/TD-TC-006016.step1.return.json; step 2: test_data/TD-TC-006016.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-FA511A0A | BUYPASS ATL105 Moneris (Canada) Credit | TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-FA511A0A — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Moneris (Canada) Credit
Segment `UNMAPPED` · Source page 511 · Derivation `business_requirement`

- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005910** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe — TC-005910 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005910.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005911** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe — TC-005911 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005911.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005912** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe — TC-005912 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005912.step1.auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005912.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005912.step2.cancellation.json`
  - **TC-005913** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe — TC-005913 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005913.step1.auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005913.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005913.step2.completion.json`
  - **TC-005914** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe — TC-005914 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005914.step1.auth-only.json` — 4 segments, 90 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005914.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005914.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-005914.step3.reversal.json`
  - **TC-005915** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe — TC-005915 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005915.step1.auth-only.json` — 4 segments, 90 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005915.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005915.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005915.step3.timeout-reversal.json`
  - **TC-005916** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe — TC-005916 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005916.step1.auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005916.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005916.step2.completion.json`
  - **TC-005917** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe — TC-005917 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005917.step1.auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005917.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005917.step2.completion.json`
  - **TC-005918** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe — TC-005918 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005918.step1.auth-only.json` — 4 segments, 60 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005918.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005918.step2.cancellation.json`
  - **TC-005919** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe — TC-005919 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005919.step1.auth-only.json` — 4 segments, 59 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005919.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-005919.step2.split-tender.json`
  - **TC-005920** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe — TC-005920 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005920.step1.auth-only.json` — 4 segments, 90 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005920.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005920.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-005920.step3.cancellation.json`
  - **TC-005921** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe — TC-005921 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005921.step1.auth-only.json` — 5 segments, 74 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005921.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005921.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005921.step3.totals.json`
  - **TC-005922** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe — TC-005922 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005922.step1.auth-only.json` — 5 segments, 77 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005922.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005922.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005922.step3.totals.json`
  - **TC-005923** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe — TC-005923 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005923.step1.auth-only.json` — 5 segments, 47 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005923.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005923.step2.totals.json`
  - **TC-005924** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe — TC-005924 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005924.step1.auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005924.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005924.step2.completion.json`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006112** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe — TC-006112 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006112.json` — 5 segments, 39 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-006113** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe — TC-006113 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006113.step1.auth-only.json` — 5 segments, 78 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006113.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006113.step2.cancellation.json`
  - **TC-006114** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe — TC-006114 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006114.step1.auth-only.json` — 5 segments, 78 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006114.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006114.step2.completion.json`
  - **TC-006115** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe — TC-006115 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006115.step1.auth-only.json` — 5 segments, 117 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006115.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006115.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006115.step3.timeout-reversal.json`
  - **TC-006116** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe — TC-006116 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006116.step1.auth-only.json` — 5 segments, 78 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006116.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006116.step2.completion.json`
  - **TC-006117** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe — TC-006117 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006117.step1.auth-only.json` — 5 segments, 78 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006117.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006117.step2.completion.json`
  - **TC-006118** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe — TC-006118 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006118.step1.auth-only.json` — 5 segments, 78 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006118.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006118.step2.cancellation.json`
  - **TC-006119** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe — TC-006119 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006119.step1.auth-only.json` — 5 segments, 77 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006119.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-006119.step2.split-tender.json`
  - **TC-006120** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe — TC-006120 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006120.step1.auth-only.json` — 5 segments, 117 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006120.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006120.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-006120.step3.cancellation.json`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005958** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device — TC-005958 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005958.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005959** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device — TC-005959 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005959.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005960** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device — TC-005960 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005960.step1.auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005960.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005960.step2.cancellation.json`
  - **TC-005961** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device — TC-005961 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005961.step1.auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005961.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005961.step2.completion.json`
  - **TC-005962** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device — TC-005962 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005962.step1.auth-only.json` — 4 segments, 90 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005962.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005962.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-005962.step3.reversal.json`
  - **TC-005963** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device — TC-005963 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005963.step1.auth-only.json` — 4 segments, 90 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005963.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005963.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005963.step3.timeout-reversal.json`
  - **TC-005964** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device — TC-005964 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005964.step1.auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005964.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005964.step2.completion.json`
  - **TC-005965** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device — TC-005965 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005965.step1.auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005965.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005965.step2.completion.json`
  - **TC-005966** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device — TC-005966 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005966.step1.auth-only.json` — 4 segments, 60 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005966.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005966.step2.cancellation.json`
  - **TC-005967** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device — TC-005967 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005967.step1.auth-only.json` — 4 segments, 59 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005967.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-005967.step2.split-tender.json`
  - **TC-005968** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device — TC-005968 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005968.step1.auth-only.json` — 4 segments, 90 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005968.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005968.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-005968.step3.cancellation.json`
  - **TC-005969** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device — TC-005969 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005969.step1.auth-only.json` — 5 segments, 74 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005969.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005969.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005969.step3.totals.json`
  - **TC-005970** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device — TC-005970 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005970.step1.auth-only.json` — 5 segments, 77 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005970.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005970.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005970.step3.totals.json`
  - **TC-005971** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device — TC-005971 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005971.step1.auth-only.json` — 5 segments, 47 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005971.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005971.step2.totals.json`
  - **TC-005972** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device — TC-005972 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005972.step1.auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005972.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005972.step2.completion.json`
  - **TC-005973** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device — TC-005973 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005973.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006121** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device — TC-006121 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006121.json` — 5 segments, 39 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-006122** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device — TC-006122 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006122.step1.auth-only.json` — 5 segments, 78 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006122.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006122.step2.cancellation.json`
  - **TC-006123** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device — TC-006123 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006123.step1.auth-only.json` — 5 segments, 78 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006123.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006123.step2.completion.json`
  - **TC-006124** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device — TC-006124 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006124.step1.auth-only.json` — 5 segments, 117 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006124.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006124.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006124.step3.timeout-reversal.json`
  - **TC-006125** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device — TC-006125 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006125.step1.auth-only.json` — 5 segments, 78 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006125.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006125.step2.completion.json`
  - **TC-006126** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device — TC-006126 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006126.step1.auth-only.json` — 5 segments, 78 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006126.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006126.step2.completion.json`
  - **TC-006127** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device — TC-006127 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006127.step1.auth-only.json` — 5 segments, 78 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006127.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006127.step2.cancellation.json`
  - **TC-006128** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device — TC-006128 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006128.step1.auth-only.json` — 5 segments, 77 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006128.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-006128.step2.split-tender.json`
  - **TC-006129** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device — TC-006129 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006129.step1.auth-only.json` — 5 segments, 117 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006129.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006129.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-006129.step3.cancellation.json`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005856** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-005856 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005856.json` — 5 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005857** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-005857 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005857.json` — 5 segments, 45 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005858** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-005858 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005858.step1.auth-only.json` — 5 segments, 72 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005858.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005858.step2.cancellation.json`
  - **TC-005859** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-005859 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005859.step1.auth-only.json` — 5 segments, 72 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005859.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005859.step2.completion.json`
  - **TC-005860** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-005860 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005860.step1.auth-only.json` — 5 segments, 102 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005860.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005860.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-005860.step3.reversal.json`
  - **TC-005861** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-005861 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005861.step1.auth-only.json` — 5 segments, 102 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005861.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005861.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005861.step3.timeout-reversal.json`
  - **TC-005862** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-005862 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005862.step1.auth-only.json` — 5 segments, 72 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005862.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005862.step2.completion.json`
  - **TC-005863** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-005863 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005863.step1.auth-only.json` — 5 segments, 72 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005863.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005863.step2.completion.json`
  - **TC-005864** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-005864 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005864.step1.auth-only.json` — 5 segments, 72 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005864.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005864.step2.cancellation.json`
  - **TC-005865** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-005865 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005865.step1.auth-only.json` — 5 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005865.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-005865.step2.split-tender.json`
  - **TC-005866** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-005866 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005866.step1.auth-only.json` — 5 segments, 75 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005866.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005866.step2.completion.json`
  - **TC-005867** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-005867 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005867.step1.auth-only.json` — 5 segments, 75 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005867.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005867.step2.completion.json`
  - **TC-005868** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-005868 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005868.step1.auth-only.json` — 5 segments, 102 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005868.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005868.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-005868.step3.cancellation.json`
  - **TC-005869** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-005869 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005869.step1.auth-only.json` — 6 segments, 86 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005869.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005869.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005869.step3.totals.json`
  - **TC-005870** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-005870 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005870.step1.auth-only.json` — 6 segments, 89 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005870.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005870.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005870.step3.totals.json`
  - **TC-005871** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-005871 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005871.step1.auth-only.json` — 6 segments, 59 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005871.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005871.step2.totals.json`
  - **TC-005872** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-005872 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005872.json` — 5 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005873** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-005873 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005873.step1.auth-only.json` — 5 segments, 72 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005873.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005873.step2.completion.json`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006081** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-006081 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006081.json` — 6 segments, 51 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-006082** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-006082 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006082.step1.auth-only.json` — 6 segments, 90 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006082.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006082.step2.cancellation.json`
  - **TC-006083** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-006083 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006083.step1.auth-only.json` — 6 segments, 90 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006083.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006083.step2.completion.json`
  - **TC-006084** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-006084 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006084.step1.auth-only.json` — 6 segments, 129 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006084.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006084.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006084.step3.timeout-reversal.json`
  - **TC-006085** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-006085 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006085.step1.auth-only.json` — 6 segments, 90 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006085.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006085.step2.completion.json`
  - **TC-006086** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-006086 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006086.step1.auth-only.json` — 6 segments, 90 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006086.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006086.step2.completion.json`
  - **TC-006087** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-006087 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006087.step1.auth-only.json` — 6 segments, 90 elements (27 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006087.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006087.step2.cancellation.json`
  - **TC-006088** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-006088 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006088.step1.auth-only.json` — 6 segments, 101 elements (31 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006088.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-006088.step2.split-tender.json`
  - **TC-006089** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-006089 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006089.step1.auth-only.json` — 6 segments, 93 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006089.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006089.step2.completion.json`
  - **TC-006090** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-006090 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006090.step1.auth-only.json` — 6 segments, 93 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006090.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006090.step2.completion.json`
  - **TC-006091** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip — TC-006091 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006091.step1.auth-only.json` — 6 segments, 129 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006091.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006091.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-006091.step3.cancellation.json`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACT@UTILITIES-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005875** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-005875 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005875.json` — 5 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005876** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-005876 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005876.json` — 5 segments, 45 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005877** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-005877 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005877.step1.auth-only.json` — 5 segments, 72 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005877.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005877.step2.cancellation.json`
  - **TC-005878** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-005878 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005878.step1.auth-only.json` — 5 segments, 72 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005878.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005878.step2.completion.json`
  - **TC-005879** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-005879 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005879.step1.auth-only.json` — 5 segments, 102 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005879.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005879.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-005879.step3.reversal.json`
  - **TC-005880** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-005880 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005880.step1.auth-only.json` — 5 segments, 102 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005880.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005880.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005880.step3.timeout-reversal.json`
  - **TC-005881** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-005881 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005881.step1.auth-only.json` — 5 segments, 72 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005881.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005881.step2.completion.json`
  - **TC-005882** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-005882 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005882.step1.auth-only.json` — 5 segments, 72 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005882.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005882.step2.completion.json`
  - **TC-005883** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-005883 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005883.step1.auth-only.json` — 5 segments, 72 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005883.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005883.step2.cancellation.json`
  - **TC-005884** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-005884 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005884.step1.auth-only.json` — 5 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005884.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-005884.step2.split-tender.json`
  - **TC-005885** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-005885 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005885.step1.auth-only.json` — 5 segments, 75 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005885.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005885.step2.completion.json`
  - **TC-005886** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-005886 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005886.step1.auth-only.json` — 5 segments, 75 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005886.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005886.step2.completion.json`
  - **TC-005887** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-005887 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005887.step1.auth-only.json` — 5 segments, 102 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005887.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005887.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-005887.step3.cancellation.json`
  - **TC-005888** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-005888 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005888.step1.auth-only.json` — 6 segments, 86 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005888.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005888.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005888.step3.totals.json`
  - **TC-005889** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-005889 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005889.step1.auth-only.json` — 6 segments, 89 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005889.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005889.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005889.step3.totals.json`
  - **TC-005890** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-005890 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005890.step1.auth-only.json` — 6 segments, 59 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005890.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005890.step2.totals.json`
  - **TC-005891** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-005891 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005891.json` — 5 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005892** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-005892 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005892.step1.auth-only.json` — 5 segments, 72 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005892.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005892.step2.completion.json`
  - **TC-006132** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-006132 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006132.json` — 5 segments, 34 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-006138** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-006138 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006138.json` — 5 segments, 36 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAA#` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006092** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-006092 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006092.json` — 6 segments, 51 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-006093** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-006093 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006093.step1.auth-only.json` — 6 segments, 90 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006093.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006093.step2.cancellation.json`
  - **TC-006094** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-006094 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006094.step1.auth-only.json` — 6 segments, 90 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006094.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006094.step2.completion.json`
  - **TC-006095** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-006095 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006095.step1.auth-only.json` — 6 segments, 129 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006095.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006095.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006095.step3.timeout-reversal.json`
  - **TC-006096** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-006096 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006096.step1.auth-only.json` — 6 segments, 90 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006096.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006096.step2.completion.json`
  - **TC-006097** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-006097 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006097.step1.auth-only.json` — 6 segments, 90 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006097.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006097.step2.completion.json`
  - **TC-006098** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-006098 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006098.step1.auth-only.json` — 6 segments, 90 elements (27 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006098.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006098.step2.cancellation.json`
  - **TC-006099** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-006099 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006099.step1.auth-only.json` — 6 segments, 101 elements (31 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006099.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-006099.step2.split-tender.json`
  - **TC-006100** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-006100 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006100.step1.auth-only.json` — 6 segments, 93 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006100.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006100.step2.completion.json`
  - **TC-006101** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-006101 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006101.step1.auth-only.json` — 6 segments, 93 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006101.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006101.step2.completion.json`
  - **TC-006102** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip — TC-006102 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006102.step1.auth-only.json` — 6 segments, 129 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006102.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006102.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-006102.step3.cancellation.json`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005942** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback — TC-005942 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005942.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005943** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback — TC-005943 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005943.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005944** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback — TC-005944 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005944.step1.auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005944.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005944.step2.cancellation.json`
  - **TC-005945** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback — TC-005945 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005945.step1.auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005945.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005945.step2.completion.json`
  - **TC-005946** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback — TC-005946 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005946.step1.auth-only.json` — 4 segments, 90 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005946.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005946.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-005946.step3.reversal.json`
  - **TC-005947** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback — TC-005947 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005947.step1.auth-only.json` — 4 segments, 90 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005947.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005947.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005947.step3.timeout-reversal.json`
  - **TC-005948** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback — TC-005948 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005948.step1.auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005948.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005948.step2.completion.json`
  - **TC-005949** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback — TC-005949 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005949.step1.auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005949.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005949.step2.completion.json`
  - **TC-005950** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback — TC-005950 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005950.step1.auth-only.json` — 4 segments, 60 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005950.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005950.step2.cancellation.json`
  - **TC-005951** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback — TC-005951 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005951.step1.auth-only.json` — 4 segments, 59 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005951.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-005951.step2.split-tender.json`
  - **TC-005952** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback — TC-005952 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005952.step1.auth-only.json` — 4 segments, 90 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005952.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005952.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-005952.step3.cancellation.json`
  - **TC-005953** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback — TC-005953 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005953.step1.auth-only.json` — 5 segments, 74 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005953.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005953.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005953.step3.totals.json`
  - **TC-005954** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback — TC-005954 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005954.step1.auth-only.json` — 5 segments, 77 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005954.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005954.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005954.step3.totals.json`
  - **TC-005955** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback — TC-005955 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005955.step1.auth-only.json` — 5 segments, 47 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005955.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005955.step2.totals.json`
  - **TC-005956** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback — TC-005956 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005956.step1.auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005956.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005956.step2.completion.json`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005894** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe — TC-005894 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005894.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005895** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe — TC-005895 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005895.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005896** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe — TC-005896 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005896.step1.auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005896.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005896.step2.cancellation.json`
  - **TC-005897** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe — TC-005897 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005897.step1.auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005897.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005897.step2.completion.json`
  - **TC-005898** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe — TC-005898 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005898.step1.auth-only.json` — 4 segments, 90 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005898.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005898.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-005898.step3.reversal.json`
  - **TC-005899** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe — TC-005899 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005899.step1.auth-only.json` — 4 segments, 90 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005899.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005899.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005899.step3.timeout-reversal.json`
  - **TC-005900** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe — TC-005900 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005900.step1.auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005900.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005900.step2.completion.json`
  - **TC-005901** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe — TC-005901 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005901.step1.auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005901.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005901.step2.completion.json`
  - **TC-005902** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe — TC-005902 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005902.step1.auth-only.json` — 4 segments, 60 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005902.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005902.step2.cancellation.json`
  - **TC-005903** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe — TC-005903 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005903.step1.auth-only.json` — 4 segments, 59 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005903.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-005903.step2.split-tender.json`
  - **TC-005904** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe — TC-005904 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005904.step1.auth-only.json` — 4 segments, 90 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005904.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005904.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-005904.step3.cancellation.json`
  - **TC-005905** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe — TC-005905 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005905.step1.auth-only.json` — 5 segments, 74 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005905.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005905.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005905.step3.totals.json`
  - **TC-005906** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe — TC-005906 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005906.step1.auth-only.json` — 5 segments, 77 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005906.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005906.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005906.step3.totals.json`
  - **TC-005907** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe — TC-005907 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005907.step1.auth-only.json` — 5 segments, 47 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005907.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005907.step2.totals.json`
  - **TC-005908** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe — TC-005908 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005908.step1.auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005908.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005908.step2.completion.json`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006103** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe — TC-006103 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006103.json` — 5 segments, 39 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-006104** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe — TC-006104 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006104.step1.auth-only.json` — 5 segments, 78 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006104.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006104.step2.cancellation.json`
  - **TC-006105** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe — TC-006105 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006105.step1.auth-only.json` — 5 segments, 78 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006105.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006105.step2.completion.json`
  - **TC-006106** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe — TC-006106 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006106.step1.auth-only.json` — 5 segments, 117 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006106.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006106.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006106.step3.timeout-reversal.json`
  - **TC-006107** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe — TC-006107 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006107.step1.auth-only.json` — 5 segments, 78 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006107.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006107.step2.completion.json`
  - **TC-006108** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe — TC-006108 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006108.step1.auth-only.json` — 5 segments, 78 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006108.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006108.step2.completion.json`
  - **TC-006109** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe — TC-006109 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006109.step1.auth-only.json` — 5 segments, 78 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006109.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006109.step2.cancellation.json`
  - **TC-006110** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe — TC-006110 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006110.step1.auth-only.json` — 5 segments, 77 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006110.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-006110.step2.split-tender.json`
  - **TC-006111** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe — TC-006111 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006111.step1.auth-only.json` — 5 segments, 117 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006111.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-006111.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-006111.step3.cancellation.json`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MAGSTRIPE@UTILITIES-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005926** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed — TC-005926 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005926.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005927** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed — TC-005927 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005927.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005928** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed — TC-005928 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005928.step1.auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005928.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005928.step2.cancellation.json`
  - **TC-005929** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed — TC-005929 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005929.step1.auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005929.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005929.step2.completion.json`
  - **TC-005930** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed — TC-005930 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005930.step1.auth-only.json` — 4 segments, 90 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005930.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005930.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-005930.step3.reversal.json`
  - **TC-005931** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed — TC-005931 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005931.step1.auth-only.json` — 4 segments, 90 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005931.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005931.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005931.step3.timeout-reversal.json`
  - **TC-005932** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed — TC-005932 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005932.step1.auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005932.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005932.step2.completion.json`
  - **TC-005933** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed — TC-005933 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005933.step1.auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005933.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005933.step2.completion.json`
  - **TC-005934** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed — TC-005934 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005934.step1.auth-only.json` — 4 segments, 60 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005934.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005934.step2.cancellation.json`
  - **TC-005935** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed — TC-005935 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005935.step1.auth-only.json` — 4 segments, 59 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005935.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-005935.step2.split-tender.json`
  - **TC-005936** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed — TC-005936 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005936.step1.auth-only.json` — 4 segments, 90 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005936.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005936.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-005936.step3.cancellation.json`
  - **TC-005937** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed — TC-005937 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005937.step1.auth-only.json` — 5 segments, 74 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005937.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005937.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005937.step3.totals.json`
  - **TC-005938** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed — TC-005938 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005938.step1.auth-only.json` — 5 segments, 77 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005938.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005938.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005938.step3.totals.json`
  - **TC-005939** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed — TC-005939 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005939.step1.auth-only.json` — 5 segments, 47 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005939.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005939.step2.totals.json`
  - **TC-005940** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed — TC-005940 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005940.step1.auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005940.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005940.step2.completion.json`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006039** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Magnetic Stripe — TC-006039 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006039.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-006040** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Magnetic Stripe — TC-006040 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006040.step1.balance-inquiry.json` — 5 segments, 47 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-006040.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006040.step2.totals.json`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006048** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Mobile Commerce Device — TC-006048 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006048.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-006049** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Mobile Commerce Device — TC-006049 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006049.step1.balance-inquiry.json` — 5 segments, 47 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-006049.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006049.step2.totals.json`
  - **TC-006050** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Mobile Commerce Device — TC-006050 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006050.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACT** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006028** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contact Chip — TC-006028 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006028.json` — 5 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-006029** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contact Chip — TC-006029 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006029.step1.balance-inquiry.json` — 6 segments, 59 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 042` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-006029.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006029.step2.totals.json`
  - **TC-006030** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contact Chip — TC-006030 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006030.json` — 5 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACTLESS** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006032** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contactless Chip — TC-006032 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006032.json` — 5 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-006033** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contactless Chip — TC-006033 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006033.step1.balance-inquiry.json` — 6 segments, 59 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 042` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-006033.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006033.step2.totals.json`
  - **TC-006034** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contactless Chip — TC-006034 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006034.json` — 5 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-006136** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contactless Chip — TC-006136 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006136.json` — 5 segments, 34 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 133` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_FALLBACK** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006045** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Chip Fallback — TC-006045 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006045.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-006046** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Chip Fallback — TC-006046 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006046.step1.balance-inquiry.json` — 5 segments, 47 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-006046.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006046.step2.totals.json`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006036** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Magnetic Stripe — TC-006036 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006036.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-006037** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Magnetic Stripe — TC-006037 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006037.step1.balance-inquiry.json` — 5 segments, 47 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-006037.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006037.step2.totals.json`
  - **TC-006135** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Magnetic Stripe — TC-006135 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006135.json` — 4 segments, 21 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-MANUAL** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006042** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Manual / Keyed — TC-006042 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006042.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-006043** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Manual / Keyed — TC-006043 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006043.step1.balance-inquiry.json` — 5 segments, 47 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-006043.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006043.step2.totals.json`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-MANUAL@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-MANUAL@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_AUTH_ONLY-MANUAL** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005974** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Authorization Only – Manual / Keyed — TC-005974 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005974.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005975** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Authorization Only – Manual / Keyed — TC-005975 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005975.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005976** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Authorization Only – Manual / Keyed — TC-005976 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005976.step1.moto-auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-005976.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005976.step2.cancellation.json`
  - **TC-005977** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Authorization Only – Manual / Keyed — TC-005977 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005977.step1.moto-auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-005977.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-005977.step2.completion.json`
  - **TC-005978** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Authorization Only – Manual / Keyed — TC-005978 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005978.step1.moto-auth-only.json` — 4 segments, 90 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-005978.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005978.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-005978.step3.cancellation.json`
  - **TC-005979** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Authorization Only – Manual / Keyed — TC-005979 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005979.step1.moto-auth-only.json` — 5 segments, 74 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-005979.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-005979.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005979.step3.totals.json`
  - **TC-005980** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Authorization Only – Manual / Keyed — TC-005980 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005980.step1.moto-auth-only.json` — 5 segments, 77 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-005980.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-005980.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005980.step3.totals.json`
  - **TC-005981** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Authorization Only – Manual / Keyed — TC-005981 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005981.step1.moto-auth-only.json` — 5 segments, 47 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-005981.step1.moto-auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005981.step2.totals.json`
  - **TC-005982** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Authorization Only – Manual / Keyed — TC-005982 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005982.step1.moto-auth-only.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-005982.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-005982.step2.completion.json`
  - **TC-005984** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Authorization Only – Manual / Keyed — TC-005984 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005984.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005985** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Authorization Only – Manual / Keyed — TC-005985 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005985.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005986** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Authorization Only – Manual / Keyed — TC-005986 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005986.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005987** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Authorization Only – Manual / Keyed — TC-005987 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005987.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005988** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Authorization Only – Manual / Keyed — TC-005988 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005988.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005989** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Authorization Only – Manual / Keyed — TC-005989 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005989.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005990** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Authorization Only – Manual / Keyed — TC-005990 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005990.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MONERIS_CANADA-MOTO_PURCHASE-MANUAL** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Purchase – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005846** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Purchase – Manual / Keyed — TC-005846 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005846.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005847** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Purchase – Manual / Keyed — TC-005847 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005847.step1.moto-purchase.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-005847.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-005847.step2.moto-reversal.json`
  - **TC-005848** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Purchase – Manual / Keyed — TC-005848 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005848.step1.moto-purchase.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-005848.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005848.step2.timeout-reversal.json`
  - **TC-005849** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Purchase – Manual / Keyed — TC-005849 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005849.step1.moto-purchase.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-005849.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005849.step2.timeout-reversal.json`
  - **TC-005850** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Purchase – Manual / Keyed — TC-005850 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005850.step1.moto-purchase.json` — 4 segments, 90 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-005850.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005850.step2.timeout-reversal.json`
    - Step 3 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-005850.step3.moto-purchase.json`
  - **TC-005851** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Purchase – Manual / Keyed — TC-005851 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005851.step1.moto-purchase.json` — 5 segments, 74 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-005851.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-005851.step2.moto-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005851.step3.totals.json`
  - **TC-005852** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Purchase – Manual / Keyed — TC-005852 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005852.step1.moto-purchase.json` — 5 segments, 74 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-005852.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005852.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005852.step3.totals.json`
  - **TC-005853** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Purchase – Manual / Keyed — TC-005853 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005853.step1.moto-purchase.json` — 5 segments, 47 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-005853.step1.moto-purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005853.step2.totals.json`
  - **TC-005855** — BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Purchase – Manual / Keyed — TC-005855 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005855.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005713** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-005713 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005713.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005715** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-005715 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005715.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005716** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-005716 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005716.json` — 4 segments, 33 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005717** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-005717 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005717.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005718** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-005718 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005718.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005720** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-005720 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005720.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005721** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-005721 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005721.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005727** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-005727 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005727.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005728** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-005728 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005728.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005729** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-005729 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005729.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005730** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-005730 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005730.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005731** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-005731 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005731.step1.purchase.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005731.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-005731.step2.reversal.json`
  - **TC-005732** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-005732 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005732.step1.purchase.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005732.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005732.step2.timeout-reversal.json`
  - **TC-005733** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-005733 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005733.step1.purchase.json` — 4 segments, 60 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005733.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-005733.step2.void.json`
  - **TC-005734** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-005734 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005734.step1.purchase.json` — 4 segments, 60 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005734.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005734.step2.timeout-reversal.json`
  - **TC-005735** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-005735 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005735.step1.purchase.json` — 4 segments, 59 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005735.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-005735.step2.split-tender.json`
  - **TC-005736** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-005736 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005736.step1.purchase.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005736.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005736.step2.timeout-reversal.json`
  - **TC-005737** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-005737 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005737.step1.purchase.json` — 4 segments, 120 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005737.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005737.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005737.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005737.step4.timeout-reversal.json`
  - **TC-005738** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-005738 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005738.step1.purchase.json` — 5 segments, 74 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005738.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-005738.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005738.step3.totals.json`
  - **TC-005739** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-005739 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005739.step1.purchase.json` — 5 segments, 74 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005739.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005739.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005739.step3.totals.json`
  - **TC-005740** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-005740 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005740.step1.purchase.json` — 5 segments, 47 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005740.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005740.step2.totals.json`
  - **TC-005743** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-005743 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005743.json` — 4 segments, 33 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005745** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-005745 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005745.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006069** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-006069 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006069.json` — 5 segments, 39 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-006071** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-006071 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-006071 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-006072** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-006072 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006072.step1.purchase.json` — 5 segments, 78 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006072.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006072.step2.timeout-reversal.json`
  - **TC-006074** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe — TC-006074 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006074.json` — 5 segments, 42 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005812** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-005812 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005812.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005814** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-005814 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005814.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005815** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-005815 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005815.json` — 4 segments, 33 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005816** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-005816 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005816.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005817** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-005817 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005817.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005819** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-005819 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005819.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005820** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-005820 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005820.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005826** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-005826 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005826.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005827** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-005827 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005827.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005828** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-005828 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005828.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005829** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-005829 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005829.json` — 5 segments, 32 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005830** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-005830 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005830.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005831** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-005831 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005831.step1.purchase.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005831.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-005831.step2.reversal.json`
  - **TC-005832** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-005832 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005832.step1.purchase.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005832.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005832.step2.timeout-reversal.json`
  - **TC-005833** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-005833 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005833.step1.purchase.json` — 4 segments, 60 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005833.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-005833.step2.void.json`
  - **TC-005834** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-005834 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005834.step1.purchase.json` — 4 segments, 60 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005834.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005834.step2.timeout-reversal.json`
  - **TC-005835** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-005835 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005835.step1.purchase.json` — 4 segments, 59 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005835.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-005835.step2.split-tender.json`
  - **TC-005836** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-005836 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005836.step1.purchase.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005836.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005836.step2.timeout-reversal.json`
  - **TC-005837** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-005837 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005837.step1.purchase.json` — 4 segments, 120 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005837.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005837.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005837.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005837.step4.timeout-reversal.json`
  - **TC-005838** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-005838 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005838.step1.purchase.json` — 5 segments, 74 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005838.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-005838.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005838.step3.totals.json`
  - **TC-005839** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-005839 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005839.step1.purchase.json` — 5 segments, 74 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005839.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005839.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005839.step3.totals.json`
  - **TC-005840** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-005840 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005840.step1.purchase.json` — 5 segments, 47 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005840.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005840.step2.totals.json`
  - **TC-005842** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-005842 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005842.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005843** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-005843 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005843.json` — 4 segments, 33 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005845** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-005845 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005845.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@MCC_5542** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006075** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-006075 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006075.json` — 5 segments, 39 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-006077** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-006077 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-006077 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-006078** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-006078 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006078.step1.purchase.json` — 5 segments, 78 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006078.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006078.step2.timeout-reversal.json`
  - **TC-006080** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-006080 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006080.json` — 5 segments, 42 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005607** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-005607 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005607.json` — 5 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005609** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-005609 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005609.json` — 5 segments, 45 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005610** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-005610 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005610.json` — 5 segments, 45 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005611** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-005611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005611.json` — 5 segments, 45 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005612** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-005612 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005612.json` — 5 segments, 45 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005614** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-005614 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005614.json` — 5 segments, 45 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005615** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-005615 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005615.json` — 5 segments, 45 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005621** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-005621 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005621.json` — 5 segments, 45 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005622** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-005622 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005622.json` — 5 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005623** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-005623 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005623.json` — 5 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005624** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-005624 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005624.json` — 5 segments, 45 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005626** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-005626 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005626.json` — 5 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005627** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-005627 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005627.step1.purchase.json` — 5 segments, 72 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005627.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-005627.step2.reversal.json`
  - **TC-005628** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-005628 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005628.step1.purchase.json` — 5 segments, 72 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005628.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005628.step2.timeout-reversal.json`
  - **TC-005629** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-005629 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005629.step1.purchase.json` — 5 segments, 72 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005629.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-005629.step2.void.json`
  - **TC-005630** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-005630 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005630.step1.purchase.json` — 5 segments, 72 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005630.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005630.step2.timeout-reversal.json`
  - **TC-005631** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-005631 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005631.step1.purchase.json` — 5 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005631.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-005631.step2.split-tender.json`
  - **TC-005632** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-005632 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005632.step1.purchase.json` — 5 segments, 72 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005632.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005632.step2.timeout-reversal.json`
  - **TC-005633** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-005633 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005633.step1.purchase.json` — 5 segments, 132 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005633.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005633.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005633.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005633.step4.timeout-reversal.json`
  - **TC-005634** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-005634 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005634.step1.purchase.json` — 6 segments, 86 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005634.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-005634.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005634.step3.totals.json`
  - **TC-005635** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-005635 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005635.step1.purchase.json` — 6 segments, 86 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005635.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005635.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005635.step3.totals.json`
  - **TC-005636** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-005636 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005636.step1.purchase.json` — 6 segments, 59 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005636.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005636.step2.totals.json`
  - **TC-005639** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-005639 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005639.json` — 5 segments, 45 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005641** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-005641 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005641.json` — 5 segments, 45 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006137** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-006137 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006137.json` — 4 segments, 33 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@MCC_5542** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006130** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-006130 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006130.json` — 6 segments, 54 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006051** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-006051 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006051.json` — 6 segments, 51 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-006053** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-006053 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-006053 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-006054** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-006054 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006054.step1.purchase.json` — 6 segments, 90 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006054.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006054.step2.timeout-reversal.json`
  - **TC-006056** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip — TC-006056 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006056.json` — 6 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACT@UTILITIES-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005642** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-005642 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005642.json` — 5 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005644** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-005644 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005644.json` — 5 segments, 45 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005645** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-005645 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005645.json` — 5 segments, 45 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005646** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-005646 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005646.json` — 5 segments, 45 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005647** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-005647 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005647.json` — 5 segments, 45 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005649** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-005649 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005649.json` — 5 segments, 45 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005650** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-005650 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005650.json` — 5 segments, 45 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005656** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-005656 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005656.json` — 5 segments, 45 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005657** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-005657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005657.json` — 5 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005658** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-005658 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005658.json` — 5 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005660** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-005660 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005660.json` — 5 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005661** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-005661 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005661.step1.purchase.json` — 5 segments, 72 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005661.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-005661.step2.reversal.json`
  - **TC-005662** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-005662 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005662.step1.purchase.json` — 5 segments, 72 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005662.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005662.step2.timeout-reversal.json`
  - **TC-005663** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-005663 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005663.step1.purchase.json` — 5 segments, 72 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005663.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-005663.step2.void.json`
  - **TC-005664** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-005664 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005664.step1.purchase.json` — 5 segments, 72 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005664.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005664.step2.timeout-reversal.json`
  - **TC-005665** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-005665 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005665.step1.purchase.json` — 5 segments, 83 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005665.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-005665.step2.split-tender.json`
  - **TC-005666** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-005666 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005666.step1.purchase.json` — 5 segments, 72 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005666.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005666.step2.timeout-reversal.json`
  - **TC-005667** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-005667 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005667.step1.purchase.json` — 5 segments, 132 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005667.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005667.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005667.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005667.step4.timeout-reversal.json`
  - **TC-005668** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-005668 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005668.step1.purchase.json` — 6 segments, 86 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005668.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-005668.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005668.step3.totals.json`
  - **TC-005669** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-005669 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005669.step1.purchase.json` — 6 segments, 86 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005669.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005669.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005669.step3.totals.json`
  - **TC-005670** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-005670 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005670.step1.purchase.json` — 6 segments, 59 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005670.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005670.step2.totals.json`
  - **TC-005673** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-005673 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005673.json` — 5 segments, 45 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005675** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-005675 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005675.json` — 5 segments, 45 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006134** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-006134 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006134.json` — 5 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 114` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@MCC_5542** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006131** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-006131 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006131.json` — 6 segments, 54 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006057** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-006057 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006057.json` — 6 segments, 51 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-006059** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-006059 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-006059 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-006060** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-006060 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006060.step1.purchase.json` — 6 segments, 90 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006060.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006060.step2.timeout-reversal.json`
  - **TC-006062** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip — TC-006062 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006062.json` — 6 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_CONTACTLESS@UTILITIES-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005779** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback — TC-005779 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005779.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005781** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback — TC-005781 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005781.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005782** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback — TC-005782 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005782.json` — 4 segments, 33 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005783** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback — TC-005783 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005783.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005784** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback — TC-005784 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005784.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005786** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback — TC-005786 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005786.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005787** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback — TC-005787 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005787.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005793** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback — TC-005793 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005793.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005794** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback — TC-005794 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005794.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005795** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback — TC-005795 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005795.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005796** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback — TC-005796 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005796.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005797** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback — TC-005797 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005797.step1.purchase.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005797.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-005797.step2.reversal.json`
  - **TC-005798** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback — TC-005798 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005798.step1.purchase.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005798.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005798.step2.timeout-reversal.json`
  - **TC-005799** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback — TC-005799 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005799.step1.purchase.json` — 4 segments, 60 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005799.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-005799.step2.void.json`
  - **TC-005800** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback — TC-005800 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005800.step1.purchase.json` — 4 segments, 60 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005800.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005800.step2.timeout-reversal.json`
  - **TC-005801** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback — TC-005801 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005801.step1.purchase.json` — 4 segments, 59 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005801.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-005801.step2.split-tender.json`
  - **TC-005802** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback — TC-005802 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005802.step1.purchase.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005802.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005802.step2.timeout-reversal.json`
  - **TC-005803** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback — TC-005803 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005803.step1.purchase.json` — 4 segments, 120 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005803.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005803.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005803.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005803.step4.timeout-reversal.json`
  - **TC-005804** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback — TC-005804 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005804.step1.purchase.json` — 5 segments, 74 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005804.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-005804.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005804.step3.totals.json`
  - **TC-005805** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback — TC-005805 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005805.step1.purchase.json` — 5 segments, 74 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005805.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005805.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005805.step3.totals.json`
  - **TC-005806** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback — TC-005806 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005806.step1.purchase.json` — 5 segments, 47 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005806.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005806.step2.totals.json`
  - **TC-005809** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback — TC-005809 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005809.json` — 4 segments, 33 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005811** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback — TC-005811 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005811.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005676** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005676 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005676.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005678** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005678 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005678.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005679** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005679 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005679.json` — 4 segments, 33 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005680** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005680 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005680.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005681** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005681.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005683** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005683 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005683.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005684** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005684 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005684.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005690** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005690 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005690.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005691** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005691 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005691.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005692** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005692 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005692.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005693** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005693 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005693.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005694** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005694 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005694.json` — 4 segments, 33 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005695** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005695 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005695.json` — 4 segments, 30 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005696** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005696 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005696.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005697** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005697 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005697.step1.purchase.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005697.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-005697.step2.reversal.json`
  - **TC-005698** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005698 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005698.step1.purchase.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005698.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005698.step2.timeout-reversal.json`
  - **TC-005699** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005699 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005699.step1.purchase.json` — 4 segments, 60 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005699.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-005699.step2.void.json`
  - **TC-005700** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005700 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005700.step1.purchase.json` — 4 segments, 60 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005700.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005700.step2.timeout-reversal.json`
  - **TC-005701** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005701 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005701.step1.purchase.json` — 4 segments, 59 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005701.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-005701.step2.split-tender.json`
  - **TC-005702** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005702 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005702.step1.purchase.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005702.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005702.step2.timeout-reversal.json`
  - **TC-005703** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005703 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005703.step1.purchase.json` — 4 segments, 120 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005703.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005703.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005703.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005703.step4.timeout-reversal.json`
  - **TC-005704** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005704 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005704.step1.purchase.json` — 5 segments, 74 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005704.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-005704.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005704.step3.totals.json`
  - **TC-005705** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005705 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005705.step1.purchase.json` — 5 segments, 74 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005705.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005705.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005705.step3.totals.json`
  - **TC-005706** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005706 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005706.step1.purchase.json` — 5 segments, 47 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005706.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005706.step2.totals.json`
  - **TC-005709** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005709 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005709.json` — 4 segments, 33 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005711** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005711 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005711.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005712** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-005712 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005712.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006063** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-006063 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006063.json` — 5 segments, 39 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-006065** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-006065 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-006065 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-006066** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-006066 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006066.step1.purchase.json` — 5 segments, 78 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 166` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006066.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-006066.step2.timeout-reversal.json`
  - **TC-006068** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe — TC-006068 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006068.json` — 5 segments, 42 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MAGSTRIPE@UTILITIES-UNATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005746** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed — TC-005746 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005746.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005748** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed — TC-005748 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005748.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005749** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed — TC-005749 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005749.json` — 4 segments, 33 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005750** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed — TC-005750 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005750.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005751** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed — TC-005751 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005751.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005753** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed — TC-005753 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005753.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005754** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed — TC-005754 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005754.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005760** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed — TC-005760 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005760.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005761** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed — TC-005761 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005761.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005762** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed — TC-005762 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005762.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005763** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed — TC-005763 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005763.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005764** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed — TC-005764 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005764.step1.purchase.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005764.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-005764.step2.reversal.json`
  - **TC-005765** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed — TC-005765 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005765.step1.purchase.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005765.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005765.step2.timeout-reversal.json`
  - **TC-005766** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed — TC-005766 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005766.step1.purchase.json` — 4 segments, 60 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005766.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-005766.step2.void.json`
  - **TC-005767** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed — TC-005767 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005767.step1.purchase.json` — 4 segments, 60 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005767.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005767.step2.timeout-reversal.json`
  - **TC-005768** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed — TC-005768 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005768.step1.purchase.json` — 4 segments, 59 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005768.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-005768.step2.split-tender.json`
  - **TC-005769** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed — TC-005769 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005769.step1.purchase.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005769.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005769.step2.timeout-reversal.json`
  - **TC-005770** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed — TC-005770 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005770.step1.purchase.json` — 4 segments, 120 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005770.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005770.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005770.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005770.step4.timeout-reversal.json`
  - **TC-005771** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed — TC-005771 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005771.step1.purchase.json` — 5 segments, 74 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005771.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-005771.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005771.step3.totals.json`
  - **TC-005772** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed — TC-005772 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005772.step1.purchase.json` — 5 segments, 74 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005772.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-005772.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005772.step3.totals.json`
  - **TC-005773** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed — TC-005773 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005773.step1.purchase.json` — 5 segments, 47 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005773.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005773.step2.totals.json`
  - **TC-005776** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed — TC-005776 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005776.json` — 4 segments, 33 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005778** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed — TC-005778 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005778.json` — 4 segments, 33 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006008** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Magnetic Stripe — TC-006008 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006008.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006009** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Magnetic Stripe — TC-006009 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006009.step1.return.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006009.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-006009.step2.void-return.json`
  - **TC-006010** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Magnetic Stripe — TC-006010 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006010.step1.return.json` — 5 segments, 77 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006010.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-006010.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006010.step3.totals.json`
  - **TC-006011** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Magnetic Stripe — TC-006011 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006011.step1.return.json` — 5 segments, 47 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006011.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006011.step2.totals.json`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006023** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device — TC-006023 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006023.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006024** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device — TC-006024 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006024.step1.return.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006024.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-006024.step2.void-return.json`
  - **TC-006025** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device — TC-006025 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006025.step1.return.json` — 5 segments, 77 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006025.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-006025.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006025.step3.totals.json`
  - **TC-006026** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device — TC-006026 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006026.step1.return.json` — 5 segments, 47 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006026.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006026.step2.totals.json`
  - **TC-006027** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device — TC-006027 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006027.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACT** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005991** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip — TC-005991 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005991.json` — 5 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005992** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip — TC-005992 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005992.step1.return.json` — 5 segments, 72 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-005992.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-005992.step2.void-return.json`
  - **TC-005993** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip — TC-005993 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005993.step1.return.json` — 6 segments, 89 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-005993.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-005993.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005993.step3.totals.json`
  - **TC-005994** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip — TC-005994 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005994.step1.return.json` — 6 segments, 59 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-005994.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005994.step2.totals.json`
  - **TC-005995** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip — TC-005995 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005995.json` — 5 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006139** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip — TC-006139 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006139.json` — 5 segments, 36 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.LocalDateandLocalTime = 00000000000` (deliberate_violation, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005997** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip — TC-005997 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005997.json` — 5 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005998** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip — TC-005998 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005998.step1.return.json` — 5 segments, 72 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-005998.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-005998.step2.void-return.json`
  - **TC-005999** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip — TC-005999 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005999.step1.return.json` — 6 segments, 89 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-005999.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-005999.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005999.step3.totals.json`
  - **TC-006000** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip — TC-006000 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006000.step1.return.json` — 6 segments, 59 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006000.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006000.step2.totals.json`
  - **TC-006001** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip — TC-006001 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006001.json` — 5 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006133** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip — TC-006133 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006133.json` — 5 segments, 35 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.AccountNumber = AAAAAAAAAAAAAAAAAAAAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone)
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_FALLBACK** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006018** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Chip Fallback — TC-006018 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006018.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006019** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Chip Fallback — TC-006019 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006019.step1.return.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006019.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-006019.step2.void-return.json`
  - **TC-006020** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Chip Fallback — TC-006020 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006020.step1.return.json` — 5 segments, 77 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006020.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-006020.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006020.step3.totals.json`
  - **TC-006021** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Chip Fallback — TC-006021 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006021.step1.return.json` — 5 segments, 47 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006021.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006021.step2.totals.json`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MAGSTRIPE** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006003** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Magnetic Stripe — TC-006003 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006003.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006004** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Magnetic Stripe — TC-006004 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006004.step1.return.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006004.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-006004.step2.void-return.json`
  - **TC-006005** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Magnetic Stripe — TC-006005 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006005.step1.return.json` — 5 segments, 77 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006005.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-006005.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006005.step3.totals.json`
  - **TC-006006** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Magnetic Stripe — TC-006006 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006006.step1.return.json` — 5 segments, 47 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006006.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006006.step2.totals.json`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MANUAL** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006013** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Manual / Keyed — TC-006013 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006013.json` — 4 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006014** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Manual / Keyed — TC-006014 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006014.step1.return.json` — 4 segments, 60 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006014.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-006014.step2.void-return.json`
  - **TC-006015** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Manual / Keyed — TC-006015 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006015.step1.return.json` — 5 segments, 77 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006015.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-006015.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006015.step3.totals.json`
  - **TC-006016** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Manual / Keyed — TC-006016 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006016.step1.return.json` — 5 segments, 47 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006016.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006016.step2.totals.json`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-MONERIS_CANADA-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-006053`
- `TC-006059`
- `TC-006065`
- `TC-006071`
- `TC-006077`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
