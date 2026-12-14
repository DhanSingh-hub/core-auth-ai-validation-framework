# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-c0771fdc0a` · Filter `full-atl105` · Selection `{"network": ["DISCOVER_NETWORK"], "platform": ["BUYPASS"], "program": ["CREDIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:03:47.692064+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:03:57.580014+00:00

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
| Total scenarios / test cases | 231 / 568 |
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
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003107 |  | PASS | test_data/TD-TC-003107.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003108 |  | PASS | test_data/TD-TC-003108.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003109 |  | PASS | step 1: test_data/TD-TC-003109.step1.auth-only.json; step 2: test_data/TD-TC-003109.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003110 |  | PASS | step 1: test_data/TD-TC-003110.step1.auth-only.json; step 2: test_data/TD-TC-003110.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003111 |  | PASS | step 1: test_data/TD-TC-003111.step1.auth-only.json; step 2: test_data/TD-TC-003111.step2.completion.json; step 3: test_data/TD-TC-003111.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003112 |  | PASS | step 1: test_data/TD-TC-003112.step1.auth-only.json; step 2: test_data/TD-TC-003112.step2.completion.json; step 3: test_data/TD-TC-003112.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003113 |  | PASS | step 1: test_data/TD-TC-003113.step1.auth-only.json; step 2: test_data/TD-TC-003113.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003114 |  | PASS | step 1: test_data/TD-TC-003114.step1.auth-only.json; step 2: test_data/TD-TC-003114.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003115 |  | PASS | step 1: test_data/TD-TC-003115.step1.auth-only.json; step 2: test_data/TD-TC-003115.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003116 |  | PASS | step 1: test_data/TD-TC-003116.step1.auth-only.json; step 2: test_data/TD-TC-003116.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003117 |  | PASS | step 1: test_data/TD-TC-003117.step1.auth-only.json; step 2: test_data/TD-TC-003117.step2.cancellation.json; step 3: test_data/TD-TC-003117.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003118 |  | PASS | step 1: test_data/TD-TC-003118.step1.auth-only.json; step 2: test_data/TD-TC-003118.step2.cancellation.json; step 3: test_data/TD-TC-003118.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003119 |  | PASS | step 1: test_data/TD-TC-003119.step1.auth-only.json; step 2: test_data/TD-TC-003119.step2.completion.json; step 3: test_data/TD-TC-003119.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003120 |  | PASS | step 1: test_data/TD-TC-003120.step1.auth-only.json; step 2: test_data/TD-TC-003120.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003121 |  | PASS | step 1: test_data/TD-TC-003121.step1.auth-only.json; step 2: test_data/TD-TC-003121.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003122 |  | PASS | test_data/TD-TC-003122.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003344 |  | PASS | test_data/TD-TC-003344.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003345 |  | PASS | step 1: test_data/TD-TC-003345.step1.auth-only.json; step 2: test_data/TD-TC-003345.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003346 |  | PASS | step 1: test_data/TD-TC-003346.step1.auth-only.json; step 2: test_data/TD-TC-003346.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003347 |  | PASS | step 1: test_data/TD-TC-003347.step1.auth-only.json; step 2: test_data/TD-TC-003347.step2.completion.json; step 3: test_data/TD-TC-003347.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003348 |  | PASS | step 1: test_data/TD-TC-003348.step1.auth-only.json; step 2: test_data/TD-TC-003348.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003349 |  | PASS | step 1: test_data/TD-TC-003349.step1.auth-only.json; step 2: test_data/TD-TC-003349.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003350 |  | PASS | step 1: test_data/TD-TC-003350.step1.auth-only.json; step 2: test_data/TD-TC-003350.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003351 |  | PASS | step 1: test_data/TD-TC-003351.step1.auth-only.json; step 2: test_data/TD-TC-003351.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003352 |  | PASS | step 1: test_data/TD-TC-003352.step1.auth-only.json; step 2: test_data/TD-TC-003352.step2.cancellation.json; step 3: test_data/TD-TC-003352.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003171 |  | PASS | test_data/TD-TC-003171.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003172 |  | PASS | test_data/TD-TC-003172.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003173 |  | PASS | step 1: test_data/TD-TC-003173.step1.auth-only.json; step 2: test_data/TD-TC-003173.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003174 |  | PASS | step 1: test_data/TD-TC-003174.step1.auth-only.json; step 2: test_data/TD-TC-003174.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003175 |  | PASS | step 1: test_data/TD-TC-003175.step1.auth-only.json; step 2: test_data/TD-TC-003175.step2.completion.json; step 3: test_data/TD-TC-003175.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003176 |  | PASS | step 1: test_data/TD-TC-003176.step1.auth-only.json; step 2: test_data/TD-TC-003176.step2.completion.json; step 3: test_data/TD-TC-003176.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003177 |  | PASS | step 1: test_data/TD-TC-003177.step1.auth-only.json; step 2: test_data/TD-TC-003177.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003178 |  | PASS | step 1: test_data/TD-TC-003178.step1.auth-only.json; step 2: test_data/TD-TC-003178.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003179 |  | PASS | step 1: test_data/TD-TC-003179.step1.auth-only.json; step 2: test_data/TD-TC-003179.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003180 |  | PASS | step 1: test_data/TD-TC-003180.step1.auth-only.json; step 2: test_data/TD-TC-003180.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003181 |  | PASS | step 1: test_data/TD-TC-003181.step1.auth-only.json; step 2: test_data/TD-TC-003181.step2.cancellation.json; step 3: test_data/TD-TC-003181.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003182 |  | PASS | step 1: test_data/TD-TC-003182.step1.auth-only.json; step 2: test_data/TD-TC-003182.step2.cancellation.json; step 3: test_data/TD-TC-003182.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003183 |  | PASS | step 1: test_data/TD-TC-003183.step1.auth-only.json; step 2: test_data/TD-TC-003183.step2.completion.json; step 3: test_data/TD-TC-003183.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003184 |  | PASS | step 1: test_data/TD-TC-003184.step1.auth-only.json; step 2: test_data/TD-TC-003184.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003185 |  | PASS | step 1: test_data/TD-TC-003185.step1.auth-only.json; step 2: test_data/TD-TC-003185.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-003186 |  | PASS | test_data/TD-TC-003186.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003353 |  | PASS | test_data/TD-TC-003353.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003354 |  | PASS | step 1: test_data/TD-TC-003354.step1.auth-only.json; step 2: test_data/TD-TC-003354.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003355 |  | PASS | step 1: test_data/TD-TC-003355.step1.auth-only.json; step 2: test_data/TD-TC-003355.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003356 |  | PASS | step 1: test_data/TD-TC-003356.step1.auth-only.json; step 2: test_data/TD-TC-003356.step2.completion.json; step 3: test_data/TD-TC-003356.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003357 |  | PASS | step 1: test_data/TD-TC-003357.step1.auth-only.json; step 2: test_data/TD-TC-003357.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003358 |  | PASS | step 1: test_data/TD-TC-003358.step1.auth-only.json; step 2: test_data/TD-TC-003358.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003359 |  | PASS | step 1: test_data/TD-TC-003359.step1.auth-only.json; step 2: test_data/TD-TC-003359.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003360 |  | PASS | step 1: test_data/TD-TC-003360.step1.auth-only.json; step 2: test_data/TD-TC-003360.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003361 |  | PASS | step 1: test_data/TD-TC-003361.step1.auth-only.json; step 2: test_data/TD-TC-003361.step2.cancellation.json; step 3: test_data/TD-TC-003361.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003155 |  | PASS | test_data/TD-TC-003155.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003156 |  | PASS | test_data/TD-TC-003156.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003157 |  | PASS | step 1: test_data/TD-TC-003157.step1.auth-only.json; step 2: test_data/TD-TC-003157.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003158 |  | PASS | step 1: test_data/TD-TC-003158.step1.auth-only.json; step 2: test_data/TD-TC-003158.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003159 |  | PASS | step 1: test_data/TD-TC-003159.step1.auth-only.json; step 2: test_data/TD-TC-003159.step2.completion.json; step 3: test_data/TD-TC-003159.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003160 |  | PASS | step 1: test_data/TD-TC-003160.step1.auth-only.json; step 2: test_data/TD-TC-003160.step2.completion.json; step 3: test_data/TD-TC-003160.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003161 |  | PASS | step 1: test_data/TD-TC-003161.step1.auth-only.json; step 2: test_data/TD-TC-003161.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003162 |  | PASS | step 1: test_data/TD-TC-003162.step1.auth-only.json; step 2: test_data/TD-TC-003162.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003163 |  | PASS | step 1: test_data/TD-TC-003163.step1.auth-only.json; step 2: test_data/TD-TC-003163.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003164 |  | PASS | step 1: test_data/TD-TC-003164.step1.auth-only.json; step 2: test_data/TD-TC-003164.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003165 |  | PASS | step 1: test_data/TD-TC-003165.step1.auth-only.json; step 2: test_data/TD-TC-003165.step2.cancellation.json; step 3: test_data/TD-TC-003165.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003166 |  | PASS | step 1: test_data/TD-TC-003166.step1.auth-only.json; step 2: test_data/TD-TC-003166.step2.cancellation.json; step 3: test_data/TD-TC-003166.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003167 |  | PASS | step 1: test_data/TD-TC-003167.step1.auth-only.json; step 2: test_data/TD-TC-003167.step2.completion.json; step 3: test_data/TD-TC-003167.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003168 |  | PASS | step 1: test_data/TD-TC-003168.step1.auth-only.json; step 2: test_data/TD-TC-003168.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003169 |  | PASS | step 1: test_data/TD-TC-003169.step1.auth-only.json; step 2: test_data/TD-TC-003169.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003170 |  | PASS | test_data/TD-TC-003170.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003053 |  | PASS | test_data/TD-TC-003053.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003054 |  | PASS | test_data/TD-TC-003054.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003055 |  | PASS | step 1: test_data/TD-TC-003055.step1.auth-only.json; step 2: test_data/TD-TC-003055.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003056 |  | PASS | step 1: test_data/TD-TC-003056.step1.auth-only.json; step 2: test_data/TD-TC-003056.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003057 |  | PASS | step 1: test_data/TD-TC-003057.step1.auth-only.json; step 2: test_data/TD-TC-003057.step2.completion.json; step 3: test_data/TD-TC-003057.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003058 |  | PASS | step 1: test_data/TD-TC-003058.step1.auth-only.json; step 2: test_data/TD-TC-003058.step2.completion.json; step 3: test_data/TD-TC-003058.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003059 |  | PASS | step 1: test_data/TD-TC-003059.step1.auth-only.json; step 2: test_data/TD-TC-003059.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003060 |  | PASS | step 1: test_data/TD-TC-003060.step1.auth-only.json; step 2: test_data/TD-TC-003060.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003061 |  | PASS | step 1: test_data/TD-TC-003061.step1.auth-only.json; step 2: test_data/TD-TC-003061.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003062 |  | PASS | step 1: test_data/TD-TC-003062.step1.auth-only.json; step 2: test_data/TD-TC-003062.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003063 |  | PASS | step 1: test_data/TD-TC-003063.step1.auth-only.json; step 2: test_data/TD-TC-003063.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003064 |  | PASS | step 1: test_data/TD-TC-003064.step1.auth-only.json; step 2: test_data/TD-TC-003064.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003065 |  | PASS | step 1: test_data/TD-TC-003065.step1.auth-only.json; step 2: test_data/TD-TC-003065.step2.cancellation.json; step 3: test_data/TD-TC-003065.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003066 |  | PASS | step 1: test_data/TD-TC-003066.step1.auth-only.json; step 2: test_data/TD-TC-003066.step2.cancellation.json; step 3: test_data/TD-TC-003066.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003067 |  | PASS | step 1: test_data/TD-TC-003067.step1.auth-only.json; step 2: test_data/TD-TC-003067.step2.completion.json; step 3: test_data/TD-TC-003067.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003068 |  | PASS | step 1: test_data/TD-TC-003068.step1.auth-only.json; step 2: test_data/TD-TC-003068.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003069 |  | PASS | test_data/TD-TC-003069.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003070 |  | PASS | step 1: test_data/TD-TC-003070.step1.auth-only.json; step 2: test_data/TD-TC-003070.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-003071 |  | PASS | test_data/TD-TC-003071.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-003313 |  | PASS | test_data/TD-TC-003313.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-003314 |  | PASS | step 1: test_data/TD-TC-003314.step1.auth-only.json; step 2: test_data/TD-TC-003314.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-003315 |  | PASS | step 1: test_data/TD-TC-003315.step1.auth-only.json; step 2: test_data/TD-TC-003315.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-003316 |  | PASS | step 1: test_data/TD-TC-003316.step1.auth-only.json; step 2: test_data/TD-TC-003316.step2.completion.json; step 3: test_data/TD-TC-003316.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-003317 |  | PASS | step 1: test_data/TD-TC-003317.step1.auth-only.json; step 2: test_data/TD-TC-003317.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-003318 |  | PASS | step 1: test_data/TD-TC-003318.step1.auth-only.json; step 2: test_data/TD-TC-003318.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-003319 |  | PASS | step 1: test_data/TD-TC-003319.step1.auth-only.json; step 2: test_data/TD-TC-003319.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-003320 |  | PASS | step 1: test_data/TD-TC-003320.step1.auth-only.json; step 2: test_data/TD-TC-003320.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-003321 |  | PASS | step 1: test_data/TD-TC-003321.step1.auth-only.json; step 2: test_data/TD-TC-003321.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-003322 |  | PASS | step 1: test_data/TD-TC-003322.step1.auth-only.json; step 2: test_data/TD-TC-003322.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-003323 |  | PASS | step 1: test_data/TD-TC-003323.step1.auth-only.json; step 2: test_data/TD-TC-003323.step2.cancellation.json; step 3: test_data/TD-TC-003323.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003072 |  | PASS | test_data/TD-TC-003072.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003073 |  | PASS | test_data/TD-TC-003073.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003074 |  | PASS | step 1: test_data/TD-TC-003074.step1.auth-only.json; step 2: test_data/TD-TC-003074.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003075 |  | PASS | step 1: test_data/TD-TC-003075.step1.auth-only.json; step 2: test_data/TD-TC-003075.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003076 |  | PASS | step 1: test_data/TD-TC-003076.step1.auth-only.json; step 2: test_data/TD-TC-003076.step2.completion.json; step 3: test_data/TD-TC-003076.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003077 |  | PASS | step 1: test_data/TD-TC-003077.step1.auth-only.json; step 2: test_data/TD-TC-003077.step2.completion.json; step 3: test_data/TD-TC-003077.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003078 |  | PASS | step 1: test_data/TD-TC-003078.step1.auth-only.json; step 2: test_data/TD-TC-003078.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003079 |  | PASS | step 1: test_data/TD-TC-003079.step1.auth-only.json; step 2: test_data/TD-TC-003079.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003080 |  | PASS | step 1: test_data/TD-TC-003080.step1.auth-only.json; step 2: test_data/TD-TC-003080.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003081 |  | PASS | step 1: test_data/TD-TC-003081.step1.auth-only.json; step 2: test_data/TD-TC-003081.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003082 |  | PASS | step 1: test_data/TD-TC-003082.step1.auth-only.json; step 2: test_data/TD-TC-003082.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003083 |  | PASS | step 1: test_data/TD-TC-003083.step1.auth-only.json; step 2: test_data/TD-TC-003083.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003084 |  | PASS | step 1: test_data/TD-TC-003084.step1.auth-only.json; step 2: test_data/TD-TC-003084.step2.cancellation.json; step 3: test_data/TD-TC-003084.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003085 |  | PASS | step 1: test_data/TD-TC-003085.step1.auth-only.json; step 2: test_data/TD-TC-003085.step2.cancellation.json; step 3: test_data/TD-TC-003085.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003086 |  | PASS | step 1: test_data/TD-TC-003086.step1.auth-only.json; step 2: test_data/TD-TC-003086.step2.completion.json; step 3: test_data/TD-TC-003086.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003087 |  | PASS | step 1: test_data/TD-TC-003087.step1.auth-only.json; step 2: test_data/TD-TC-003087.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003088 |  | PASS | test_data/TD-TC-003088.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003089 |  | PASS | step 1: test_data/TD-TC-003089.step1.auth-only.json; step 2: test_data/TD-TC-003089.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003090 |  | PASS | test_data/TD-TC-003090.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003364 |  | PASS | test_data/TD-TC-003364.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-003370 |  | PASS | test_data/TD-TC-003370.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-003324 |  | PASS | test_data/TD-TC-003324.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-003325 |  | PASS | step 1: test_data/TD-TC-003325.step1.auth-only.json; step 2: test_data/TD-TC-003325.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-003326 |  | PASS | step 1: test_data/TD-TC-003326.step1.auth-only.json; step 2: test_data/TD-TC-003326.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-003327 |  | PASS | step 1: test_data/TD-TC-003327.step1.auth-only.json; step 2: test_data/TD-TC-003327.step2.completion.json; step 3: test_data/TD-TC-003327.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-003328 |  | PASS | step 1: test_data/TD-TC-003328.step1.auth-only.json; step 2: test_data/TD-TC-003328.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-003329 |  | PASS | step 1: test_data/TD-TC-003329.step1.auth-only.json; step 2: test_data/TD-TC-003329.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-003330 |  | PASS | step 1: test_data/TD-TC-003330.step1.auth-only.json; step 2: test_data/TD-TC-003330.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-003331 |  | PASS | step 1: test_data/TD-TC-003331.step1.auth-only.json; step 2: test_data/TD-TC-003331.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-003332 |  | PASS | step 1: test_data/TD-TC-003332.step1.auth-only.json; step 2: test_data/TD-TC-003332.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-003333 |  | PASS | step 1: test_data/TD-TC-003333.step1.auth-only.json; step 2: test_data/TD-TC-003333.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-003334 |  | PASS | step 1: test_data/TD-TC-003334.step1.auth-only.json; step 2: test_data/TD-TC-003334.step2.cancellation.json; step 3: test_data/TD-TC-003334.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003139 |  | PASS | test_data/TD-TC-003139.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003140 |  | PASS | test_data/TD-TC-003140.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003141 |  | PASS | step 1: test_data/TD-TC-003141.step1.auth-only.json; step 2: test_data/TD-TC-003141.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003142 |  | PASS | step 1: test_data/TD-TC-003142.step1.auth-only.json; step 2: test_data/TD-TC-003142.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003143 |  | PASS | step 1: test_data/TD-TC-003143.step1.auth-only.json; step 2: test_data/TD-TC-003143.step2.completion.json; step 3: test_data/TD-TC-003143.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003144 |  | PASS | step 1: test_data/TD-TC-003144.step1.auth-only.json; step 2: test_data/TD-TC-003144.step2.completion.json; step 3: test_data/TD-TC-003144.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003145 |  | PASS | step 1: test_data/TD-TC-003145.step1.auth-only.json; step 2: test_data/TD-TC-003145.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003146 |  | PASS | step 1: test_data/TD-TC-003146.step1.auth-only.json; step 2: test_data/TD-TC-003146.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003147 |  | PASS | step 1: test_data/TD-TC-003147.step1.auth-only.json; step 2: test_data/TD-TC-003147.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003148 |  | PASS | step 1: test_data/TD-TC-003148.step1.auth-only.json; step 2: test_data/TD-TC-003148.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003149 |  | PASS | step 1: test_data/TD-TC-003149.step1.auth-only.json; step 2: test_data/TD-TC-003149.step2.cancellation.json; step 3: test_data/TD-TC-003149.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003150 |  | PASS | step 1: test_data/TD-TC-003150.step1.auth-only.json; step 2: test_data/TD-TC-003150.step2.cancellation.json; step 3: test_data/TD-TC-003150.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003151 |  | PASS | step 1: test_data/TD-TC-003151.step1.auth-only.json; step 2: test_data/TD-TC-003151.step2.completion.json; step 3: test_data/TD-TC-003151.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003152 |  | PASS | step 1: test_data/TD-TC-003152.step1.auth-only.json; step 2: test_data/TD-TC-003152.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003153 |  | PASS | step 1: test_data/TD-TC-003153.step1.auth-only.json; step 2: test_data/TD-TC-003153.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-003154 |  | PASS | test_data/TD-TC-003154.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003091 |  | PASS | test_data/TD-TC-003091.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003092 |  | PASS | test_data/TD-TC-003092.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003093 |  | PASS | step 1: test_data/TD-TC-003093.step1.auth-only.json; step 2: test_data/TD-TC-003093.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003094 |  | PASS | step 1: test_data/TD-TC-003094.step1.auth-only.json; step 2: test_data/TD-TC-003094.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003095 |  | PASS | step 1: test_data/TD-TC-003095.step1.auth-only.json; step 2: test_data/TD-TC-003095.step2.completion.json; step 3: test_data/TD-TC-003095.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003096 |  | PASS | step 1: test_data/TD-TC-003096.step1.auth-only.json; step 2: test_data/TD-TC-003096.step2.completion.json; step 3: test_data/TD-TC-003096.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003097 |  | PASS | step 1: test_data/TD-TC-003097.step1.auth-only.json; step 2: test_data/TD-TC-003097.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003098 |  | PASS | step 1: test_data/TD-TC-003098.step1.auth-only.json; step 2: test_data/TD-TC-003098.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003099 |  | PASS | step 1: test_data/TD-TC-003099.step1.auth-only.json; step 2: test_data/TD-TC-003099.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003100 |  | PASS | step 1: test_data/TD-TC-003100.step1.auth-only.json; step 2: test_data/TD-TC-003100.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003101 |  | PASS | step 1: test_data/TD-TC-003101.step1.auth-only.json; step 2: test_data/TD-TC-003101.step2.cancellation.json; step 3: test_data/TD-TC-003101.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003102 |  | PASS | step 1: test_data/TD-TC-003102.step1.auth-only.json; step 2: test_data/TD-TC-003102.step2.cancellation.json; step 3: test_data/TD-TC-003102.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003103 |  | PASS | step 1: test_data/TD-TC-003103.step1.auth-only.json; step 2: test_data/TD-TC-003103.step2.completion.json; step 3: test_data/TD-TC-003103.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003104 |  | PASS | step 1: test_data/TD-TC-003104.step1.auth-only.json; step 2: test_data/TD-TC-003104.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003105 |  | PASS | step 1: test_data/TD-TC-003105.step1.auth-only.json; step 2: test_data/TD-TC-003105.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-003106 |  | PASS | test_data/TD-TC-003106.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003335 |  | PASS | test_data/TD-TC-003335.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003336 |  | PASS | step 1: test_data/TD-TC-003336.step1.auth-only.json; step 2: test_data/TD-TC-003336.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003337 |  | PASS | step 1: test_data/TD-TC-003337.step1.auth-only.json; step 2: test_data/TD-TC-003337.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003338 |  | PASS | step 1: test_data/TD-TC-003338.step1.auth-only.json; step 2: test_data/TD-TC-003338.step2.completion.json; step 3: test_data/TD-TC-003338.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003339 |  | PASS | step 1: test_data/TD-TC-003339.step1.auth-only.json; step 2: test_data/TD-TC-003339.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003340 |  | PASS | step 1: test_data/TD-TC-003340.step1.auth-only.json; step 2: test_data/TD-TC-003340.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003341 |  | PASS | step 1: test_data/TD-TC-003341.step1.auth-only.json; step 2: test_data/TD-TC-003341.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003342 |  | PASS | step 1: test_data/TD-TC-003342.step1.auth-only.json; step 2: test_data/TD-TC-003342.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003343 |  | PASS | step 1: test_data/TD-TC-003343.step1.auth-only.json; step 2: test_data/TD-TC-003343.step2.cancellation.json; step 3: test_data/TD-TC-003343.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL | business_scenario | request | TC-003123 |  | PASS | test_data/TD-TC-003123.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL | business_scenario | request | TC-003124 |  | PASS | test_data/TD-TC-003124.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL | business_scenario | request | TC-003125 |  | PASS | step 1: test_data/TD-TC-003125.step1.auth-only.json; step 2: test_data/TD-TC-003125.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL | business_scenario | request | TC-003126 |  | PASS | step 1: test_data/TD-TC-003126.step1.auth-only.json; step 2: test_data/TD-TC-003126.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL | business_scenario | request | TC-003127 |  | PASS | step 1: test_data/TD-TC-003127.step1.auth-only.json; step 2: test_data/TD-TC-003127.step2.completion.json; step 3: test_data/TD-TC-003127.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL | business_scenario | request | TC-003128 |  | PASS | step 1: test_data/TD-TC-003128.step1.auth-only.json; step 2: test_data/TD-TC-003128.step2.completion.json; step 3: test_data/TD-TC-003128.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL | business_scenario | request | TC-003129 |  | PASS | step 1: test_data/TD-TC-003129.step1.auth-only.json; step 2: test_data/TD-TC-003129.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL | business_scenario | request | TC-003130 |  | PASS | step 1: test_data/TD-TC-003130.step1.auth-only.json; step 2: test_data/TD-TC-003130.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL | business_scenario | request | TC-003131 |  | PASS | step 1: test_data/TD-TC-003131.step1.auth-only.json; step 2: test_data/TD-TC-003131.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL | business_scenario | request | TC-003132 |  | PASS | step 1: test_data/TD-TC-003132.step1.auth-only.json; step 2: test_data/TD-TC-003132.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL | business_scenario | request | TC-003133 |  | PASS | step 1: test_data/TD-TC-003133.step1.auth-only.json; step 2: test_data/TD-TC-003133.step2.cancellation.json; step 3: test_data/TD-TC-003133.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL | business_scenario | request | TC-003134 |  | PASS | step 1: test_data/TD-TC-003134.step1.auth-only.json; step 2: test_data/TD-TC-003134.step2.cancellation.json; step 3: test_data/TD-TC-003134.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL | business_scenario | request | TC-003135 |  | PASS | step 1: test_data/TD-TC-003135.step1.auth-only.json; step 2: test_data/TD-TC-003135.step2.completion.json; step 3: test_data/TD-TC-003135.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL | business_scenario | request | TC-003136 |  | PASS | step 1: test_data/TD-TC-003136.step1.auth-only.json; step 2: test_data/TD-TC-003136.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL | business_scenario | request | TC-003137 |  | PASS | step 1: test_data/TD-TC-003137.step1.auth-only.json; step 2: test_data/TD-TC-003137.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL | business_scenario | request | TC-003138 |  | PASS | test_data/TD-TC-003138.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003268 |  | PASS | test_data/TD-TC-003268.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003269 |  | PASS | step 1: test_data/TD-TC-003269.step1.balance-inquiry.json; step 2: test_data/TD-TC-003269.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003270 |  | PASS | test_data/TD-TC-003270.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-003280 |  | PASS | test_data/TD-TC-003280.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-003281 |  | PASS | step 1: test_data/TD-TC-003281.step1.balance-inquiry.json; step 2: test_data/TD-TC-003281.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-003282 |  | PASS | test_data/TD-TC-003282.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003277 |  | PASS | test_data/TD-TC-003277.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003278 |  | PASS | step 1: test_data/TD-TC-003278.step1.balance-inquiry.json; step 2: test_data/TD-TC-003278.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003279 |  | PASS | test_data/TD-TC-003279.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-003257 |  | PASS | test_data/TD-TC-003257.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-003258 |  | PASS | step 1: test_data/TD-TC-003258.step1.balance-inquiry.json; step 2: test_data/TD-TC-003258.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-003259 |  | PASS | test_data/TD-TC-003259.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-003260 |  | PASS | test_data/TD-TC-003260.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-003261 |  | PASS | test_data/TD-TC-003261.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-003262 |  | PASS | step 1: test_data/TD-TC-003262.step1.balance-inquiry.json; step 2: test_data/TD-TC-003262.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-003263 |  | PASS | test_data/TD-TC-003263.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-003264 |  | PASS | test_data/TD-TC-003264.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-003368 |  | PASS | test_data/TD-TC-003368.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-003274 |  | PASS | test_data/TD-TC-003274.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-003275 |  | PASS | step 1: test_data/TD-TC-003275.step1.balance-inquiry.json; step 2: test_data/TD-TC-003275.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-003276 |  | PASS | test_data/TD-TC-003276.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-003265 |  | PASS | test_data/TD-TC-003265.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-003266 |  | PASS | step 1: test_data/TD-TC-003266.step1.balance-inquiry.json; step 2: test_data/TD-TC-003266.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-003267 |  | PASS | test_data/TD-TC-003267.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-003271 |  | PASS | test_data/TD-TC-003271.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-003272 |  | PASS | step 1: test_data/TD-TC-003272.step1.balance-inquiry.json; step 2: test_data/TD-TC-003272.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-003273 |  | PASS | test_data/TD-TC-003273.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003204 |  | PASS | test_data/TD-TC-003204.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003205 |  | PASS | test_data/TD-TC-003205.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003206 |  | PASS | step 1: test_data/TD-TC-003206.step1.moto-auth-only.json; step 2: test_data/TD-TC-003206.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003207 |  | PASS | step 1: test_data/TD-TC-003207.step1.moto-auth-only.json; step 2: test_data/TD-TC-003207.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003208 |  | PASS | step 1: test_data/TD-TC-003208.step1.moto-auth-only.json; step 2: test_data/TD-TC-003208.step2.cancellation.json; step 3: test_data/TD-TC-003208.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003209 |  | PASS | step 1: test_data/TD-TC-003209.step1.moto-auth-only.json; step 2: test_data/TD-TC-003209.step2.cancellation.json; step 3: test_data/TD-TC-003209.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003210 |  | PASS | step 1: test_data/TD-TC-003210.step1.moto-auth-only.json; step 2: test_data/TD-TC-003210.step2.completion.json; step 3: test_data/TD-TC-003210.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003211 |  | PASS | step 1: test_data/TD-TC-003211.step1.moto-auth-only.json; step 2: test_data/TD-TC-003211.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003212 |  | PASS | step 1: test_data/TD-TC-003212.step1.moto-auth-only.json; step 2: test_data/TD-TC-003212.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003213 |  | PASS | test_data/TD-TC-003213.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-003214 |  | PASS | test_data/TD-TC-003214.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003187 |  | PASS | test_data/TD-TC-003187.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003188 |  | PASS | test_data/TD-TC-003188.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003189 |  | PASS | step 1: test_data/TD-TC-003189.step1.moto-auth-only.json; step 2: test_data/TD-TC-003189.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003190 |  | PASS | step 1: test_data/TD-TC-003190.step1.moto-auth-only.json; step 2: test_data/TD-TC-003190.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003191 |  | PASS | step 1: test_data/TD-TC-003191.step1.moto-auth-only.json; step 2: test_data/TD-TC-003191.step2.cancellation.json; step 3: test_data/TD-TC-003191.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003192 |  | PASS | step 1: test_data/TD-TC-003192.step1.moto-auth-only.json; step 2: test_data/TD-TC-003192.step2.cancellation.json; step 3: test_data/TD-TC-003192.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003193 |  | PASS | step 1: test_data/TD-TC-003193.step1.moto-auth-only.json; step 2: test_data/TD-TC-003193.step2.completion.json; step 3: test_data/TD-TC-003193.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003194 |  | PASS | step 1: test_data/TD-TC-003194.step1.moto-auth-only.json; step 2: test_data/TD-TC-003194.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003195 |  | PASS | step 1: test_data/TD-TC-003195.step1.moto-auth-only.json; step 2: test_data/TD-TC-003195.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003196 |  | PASS | test_data/TD-TC-003196.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003197 |  | PASS | test_data/TD-TC-003197.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003198 |  | PASS | test_data/TD-TC-003198.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003199 |  | PASS | test_data/TD-TC-003199.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003200 |  | PASS | test_data/TD-TC-003200.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003201 |  | PASS | test_data/TD-TC-003201.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003202 |  | PASS | test_data/TD-TC-003202.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-003203 |  | PASS | test_data/TD-TC-003203.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-003043 |  | PASS | test_data/TD-TC-003043.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-003044 |  | PASS | step 1: test_data/TD-TC-003044.step1.moto-purchase.json; step 2: test_data/TD-TC-003044.step2.moto-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-003045 |  | PASS | step 1: test_data/TD-TC-003045.step1.moto-purchase.json; step 2: test_data/TD-TC-003045.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-003046 |  | PASS | step 1: test_data/TD-TC-003046.step1.moto-purchase.json; step 2: test_data/TD-TC-003046.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-003047 |  | PASS | step 1: test_data/TD-TC-003047.step1.moto-purchase.json; step 2: test_data/TD-TC-003047.step2.timeout-reversal.json; step 3: test_data/TD-TC-003047.step3.moto-purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-003048 |  | PASS | step 1: test_data/TD-TC-003048.step1.moto-purchase.json; step 2: test_data/TD-TC-003048.step2.moto-reversal.json; step 3: test_data/TD-TC-003048.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-003049 |  | PASS | step 1: test_data/TD-TC-003049.step1.moto-purchase.json; step 2: test_data/TD-TC-003049.step2.timeout-reversal.json; step 3: test_data/TD-TC-003049.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-003050 |  | PASS | step 1: test_data/TD-TC-003050.step1.moto-purchase.json; step 2: test_data/TD-TC-003050.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-003051 |  | PASS | test_data/TD-TC-003051.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-003052 |  | PASS | test_data/TD-TC-003052.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-003033 |  | PASS | test_data/TD-TC-003033.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-003034 |  | PASS | step 1: test_data/TD-TC-003034.step1.moto-purchase.json; step 2: test_data/TD-TC-003034.step2.moto-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-003035 |  | PASS | step 1: test_data/TD-TC-003035.step1.moto-purchase.json; step 2: test_data/TD-TC-003035.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-003036 |  | PASS | step 1: test_data/TD-TC-003036.step1.moto-purchase.json; step 2: test_data/TD-TC-003036.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-003037 |  | PASS | step 1: test_data/TD-TC-003037.step1.moto-purchase.json; step 2: test_data/TD-TC-003037.step2.timeout-reversal.json; step 3: test_data/TD-TC-003037.step3.moto-purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-003038 |  | PASS | step 1: test_data/TD-TC-003038.step1.moto-purchase.json; step 2: test_data/TD-TC-003038.step2.moto-reversal.json; step 3: test_data/TD-TC-003038.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-003039 |  | PASS | step 1: test_data/TD-TC-003039.step1.moto-purchase.json; step 2: test_data/TD-TC-003039.step2.timeout-reversal.json; step 3: test_data/TD-TC-003039.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-003040 |  | PASS | step 1: test_data/TD-TC-003040.step1.moto-purchase.json; step 2: test_data/TD-TC-003040.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-003041 |  | PASS | test_data/TD-TC-003041.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-003042 |  | PASS | test_data/TD-TC-003042.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002832 |  | PASS | test_data/TD-TC-002832.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002834 |  | PASS | test_data/TD-TC-002834.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002835 |  | PASS | test_data/TD-TC-002835.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002836 |  | PASS | test_data/TD-TC-002836.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002837 |  | PASS | test_data/TD-TC-002837.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002839 |  | PASS | test_data/TD-TC-002839.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002840 |  | PASS | test_data/TD-TC-002840.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002846 |  | PASS | test_data/TD-TC-002846.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002847 |  | PASS | test_data/TD-TC-002847.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002848 |  | PASS | test_data/TD-TC-002848.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002849 |  | PASS | test_data/TD-TC-002849.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002850 |  | REJECT | test_data/TD-TC-002850.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002851 |  | REJECT | test_data/TD-TC-002851.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002852 |  | PASS | test_data/TD-TC-002852.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002853 |  | PASS | test_data/TD-TC-002853.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002854 |  | PASS | test_data/TD-TC-002854.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002855 |  | PASS | step 1: test_data/TD-TC-002855.step1.purchase.json; step 2: test_data/TD-TC-002855.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002856 |  | PASS | step 1: test_data/TD-TC-002856.step1.purchase.json; step 2: test_data/TD-TC-002856.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002857 |  | PASS | step 1: test_data/TD-TC-002857.step1.purchase.json; step 2: test_data/TD-TC-002857.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002858 |  | PASS | step 1: test_data/TD-TC-002858.step1.purchase.json; step 2: test_data/TD-TC-002858.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002859 |  | PASS | step 1: test_data/TD-TC-002859.step1.purchase.json; step 2: test_data/TD-TC-002859.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002860 |  | PASS | step 1: test_data/TD-TC-002860.step1.purchase.json; step 2: test_data/TD-TC-002860.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002861 |  | PASS | step 1: test_data/TD-TC-002861.step1.purchase.json; step 2: test_data/TD-TC-002861.step2.timeout-reversal.json; step 3: test_data/TD-TC-002861.step3.timeout-reversal.json; step 4: test_data/TD-TC-002861.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002862 |  | PASS | step 1: test_data/TD-TC-002862.step1.purchase.json; step 2: test_data/TD-TC-002862.step2.reversal.json; step 3: test_data/TD-TC-002862.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002863 |  | PASS | step 1: test_data/TD-TC-002863.step1.purchase.json; step 2: test_data/TD-TC-002863.step2.timeout-reversal.json; step 3: test_data/TD-TC-002863.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002864 |  | PASS | step 1: test_data/TD-TC-002864.step1.purchase.json; step 2: test_data/TD-TC-002864.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002866 |  | PASS | test_data/TD-TC-002866.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002867 |  | PASS | test_data/TD-TC-002867.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002868 |  | PASS | test_data/TD-TC-002868.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003301 |  | PASS | test_data/TD-TC-003301.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003303 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003304 |  | PASS | step 1: test_data/TD-TC-003304.step1.purchase.json; step 2: test_data/TD-TC-003304.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003306 |  | PASS | test_data/TD-TC-003306.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002992 |  | PASS | test_data/TD-TC-002992.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002994 |  | PASS | test_data/TD-TC-002994.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002995 |  | PASS | test_data/TD-TC-002995.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002996 |  | PASS | test_data/TD-TC-002996.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002997 |  | PASS | test_data/TD-TC-002997.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002999 |  | PASS | test_data/TD-TC-002999.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003000 |  | PASS | test_data/TD-TC-003000.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003006 |  | PASS | test_data/TD-TC-003006.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003007 |  | PASS | test_data/TD-TC-003007.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003008 |  | PASS | test_data/TD-TC-003008.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003009 |  | PASS | test_data/TD-TC-003009.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003010 |  | REJECT | test_data/TD-TC-003010.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003011 |  | REJECT | test_data/TD-TC-003011.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003012 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003013 |  | PASS | test_data/TD-TC-003013.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003014 |  | PASS | test_data/TD-TC-003014.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003015 |  | PASS | test_data/TD-TC-003015.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003016 |  | PASS | step 1: test_data/TD-TC-003016.step1.purchase.json; step 2: test_data/TD-TC-003016.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003017 |  | PASS | step 1: test_data/TD-TC-003017.step1.purchase.json; step 2: test_data/TD-TC-003017.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003018 |  | PASS | step 1: test_data/TD-TC-003018.step1.purchase.json; step 2: test_data/TD-TC-003018.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003019 |  | PASS | step 1: test_data/TD-TC-003019.step1.purchase.json; step 2: test_data/TD-TC-003019.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003020 |  | PASS | step 1: test_data/TD-TC-003020.step1.purchase.json; step 2: test_data/TD-TC-003020.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003021 |  | PASS | step 1: test_data/TD-TC-003021.step1.purchase.json; step 2: test_data/TD-TC-003021.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003022 |  | PASS | step 1: test_data/TD-TC-003022.step1.purchase.json; step 2: test_data/TD-TC-003022.step2.timeout-reversal.json; step 3: test_data/TD-TC-003022.step3.timeout-reversal.json; step 4: test_data/TD-TC-003022.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003023 |  | PASS | step 1: test_data/TD-TC-003023.step1.purchase.json; step 2: test_data/TD-TC-003023.step2.reversal.json; step 3: test_data/TD-TC-003023.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003024 |  | PASS | step 1: test_data/TD-TC-003024.step1.purchase.json; step 2: test_data/TD-TC-003024.step2.timeout-reversal.json; step 3: test_data/TD-TC-003024.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003025 |  | PASS | step 1: test_data/TD-TC-003025.step1.purchase.json; step 2: test_data/TD-TC-003025.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003027 |  | PASS | test_data/TD-TC-003027.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003028 |  | PASS | test_data/TD-TC-003028.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-003029 |  | PASS | test_data/TD-TC-003029.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003307 |  | PASS | test_data/TD-TC-003307.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003309 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003310 |  | PASS | step 1: test_data/TD-TC-003310.step1.purchase.json; step 2: test_data/TD-TC-003310.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003312 |  | PASS | test_data/TD-TC-003312.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002952 |  | PASS | test_data/TD-TC-002952.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002954 |  | PASS | test_data/TD-TC-002954.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002955 |  | PASS | test_data/TD-TC-002955.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002956 |  | PASS | test_data/TD-TC-002956.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002957 |  | PASS | test_data/TD-TC-002957.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002959 |  | PASS | test_data/TD-TC-002959.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002960 |  | PASS | test_data/TD-TC-002960.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002966 |  | PASS | test_data/TD-TC-002966.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002967 |  | PASS | test_data/TD-TC-002967.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002968 |  | PASS | test_data/TD-TC-002968.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002969 |  | REJECT | test_data/TD-TC-002969.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002970 |  | REJECT | test_data/TD-TC-002970.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002971 |  | PASS | test_data/TD-TC-002971.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002972 |  | PASS | test_data/TD-TC-002972.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002973 |  | PASS | test_data/TD-TC-002973.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002974 |  | PASS | step 1: test_data/TD-TC-002974.step1.purchase.json; step 2: test_data/TD-TC-002974.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002975 |  | PASS | step 1: test_data/TD-TC-002975.step1.purchase.json; step 2: test_data/TD-TC-002975.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002976 |  | PASS | step 1: test_data/TD-TC-002976.step1.purchase.json; step 2: test_data/TD-TC-002976.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002977 |  | PASS | step 1: test_data/TD-TC-002977.step1.purchase.json; step 2: test_data/TD-TC-002977.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002978 |  | PASS | step 1: test_data/TD-TC-002978.step1.purchase.json; step 2: test_data/TD-TC-002978.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002979 |  | PASS | step 1: test_data/TD-TC-002979.step1.purchase.json; step 2: test_data/TD-TC-002979.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002980 |  | PASS | step 1: test_data/TD-TC-002980.step1.purchase.json; step 2: test_data/TD-TC-002980.step2.timeout-reversal.json; step 3: test_data/TD-TC-002980.step3.timeout-reversal.json; step 4: test_data/TD-TC-002980.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002981 |  | PASS | step 1: test_data/TD-TC-002981.step1.purchase.json; step 2: test_data/TD-TC-002981.step2.reversal.json; step 3: test_data/TD-TC-002981.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002982 |  | PASS | step 1: test_data/TD-TC-002982.step1.purchase.json; step 2: test_data/TD-TC-002982.step2.timeout-reversal.json; step 3: test_data/TD-TC-002982.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002983 |  | PASS | step 1: test_data/TD-TC-002983.step1.purchase.json; step 2: test_data/TD-TC-002983.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002985 |  | PASS | test_data/TD-TC-002985.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002986 |  | PASS | test_data/TD-TC-002986.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002987 |  | PASS | test_data/TD-TC-002987.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-002989 |  | PASS | test_data/TD-TC-002989.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002695 |  | PASS | test_data/TD-TC-002695.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002697 |  | PASS | test_data/TD-TC-002697.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002698 |  | PASS | test_data/TD-TC-002698.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002699 |  | PASS | test_data/TD-TC-002699.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002700 |  | PASS | test_data/TD-TC-002700.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002702 |  | PASS | test_data/TD-TC-002702.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002703 |  | PASS | test_data/TD-TC-002703.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002709 |  | PASS | test_data/TD-TC-002709.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002710 |  | PASS | test_data/TD-TC-002710.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002711 |  | PASS | test_data/TD-TC-002711.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002712 |  | PASS | test_data/TD-TC-002712.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002713 |  | REJECT | test_data/TD-TC-002713.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002714 |  | REJECT | test_data/TD-TC-002714.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002715 |  | PASS | test_data/TD-TC-002715.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002717 |  | PASS | test_data/TD-TC-002717.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002718 |  | PASS | test_data/TD-TC-002718.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002719 |  | PASS | test_data/TD-TC-002719.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002720 |  | PASS | step 1: test_data/TD-TC-002720.step1.purchase.json; step 2: test_data/TD-TC-002720.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002721 |  | PASS | step 1: test_data/TD-TC-002721.step1.purchase.json; step 2: test_data/TD-TC-002721.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002722 |  | PASS | step 1: test_data/TD-TC-002722.step1.purchase.json; step 2: test_data/TD-TC-002722.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002723 |  | PASS | step 1: test_data/TD-TC-002723.step1.purchase.json; step 2: test_data/TD-TC-002723.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002724 |  | PASS | step 1: test_data/TD-TC-002724.step1.purchase.json; step 2: test_data/TD-TC-002724.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002725 |  | PASS | step 1: test_data/TD-TC-002725.step1.purchase.json; step 2: test_data/TD-TC-002725.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002726 |  | PASS | step 1: test_data/TD-TC-002726.step1.purchase.json; step 2: test_data/TD-TC-002726.step2.timeout-reversal.json; step 3: test_data/TD-TC-002726.step3.timeout-reversal.json; step 4: test_data/TD-TC-002726.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002727 |  | PASS | step 1: test_data/TD-TC-002727.step1.purchase.json; step 2: test_data/TD-TC-002727.step2.reversal.json; step 3: test_data/TD-TC-002727.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002728 |  | PASS | step 1: test_data/TD-TC-002728.step1.purchase.json; step 2: test_data/TD-TC-002728.step2.timeout-reversal.json; step 3: test_data/TD-TC-002728.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002729 |  | PASS | step 1: test_data/TD-TC-002729.step1.purchase.json; step 2: test_data/TD-TC-002729.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002731 |  | PASS | test_data/TD-TC-002731.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002732 |  | PASS | test_data/TD-TC-002732.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002733 |  | PASS | test_data/TD-TC-002733.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT | business_scenario | request | TC-003369 |  | PASS | test_data/TD-TC-003369.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@MCC_5542 | business_scenario | request | TC-003362 |  | PASS | test_data/TD-TC-003362.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-003283 |  | PASS | test_data/TD-TC-003283.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-003285 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-003286 |  | PASS | step 1: test_data/TD-TC-003286.step1.purchase.json; step 2: test_data/TD-TC-003286.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-003288 |  | PASS | test_data/TD-TC-003288.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002737 |  | PASS | test_data/TD-TC-002737.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002739 |  | PASS | test_data/TD-TC-002739.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002740 |  | PASS | test_data/TD-TC-002740.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002741 |  | PASS | test_data/TD-TC-002741.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002742 |  | PASS | test_data/TD-TC-002742.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002744 |  | PASS | test_data/TD-TC-002744.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002745 |  | PASS | test_data/TD-TC-002745.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002751 |  | PASS | test_data/TD-TC-002751.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002752 |  | PASS | test_data/TD-TC-002752.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002753 |  | PASS | test_data/TD-TC-002753.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002754 |  | PASS | test_data/TD-TC-002754.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002755 |  | REJECT | test_data/TD-TC-002755.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002756 |  | REJECT | test_data/TD-TC-002756.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002758 |  | PASS | test_data/TD-TC-002758.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002759 |  | PASS | test_data/TD-TC-002759.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002760 |  | PASS | test_data/TD-TC-002760.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002761 |  | PASS | step 1: test_data/TD-TC-002761.step1.purchase.json; step 2: test_data/TD-TC-002761.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002762 |  | PASS | step 1: test_data/TD-TC-002762.step1.purchase.json; step 2: test_data/TD-TC-002762.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002763 |  | PASS | step 1: test_data/TD-TC-002763.step1.purchase.json; step 2: test_data/TD-TC-002763.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002764 |  | PASS | step 1: test_data/TD-TC-002764.step1.purchase.json; step 2: test_data/TD-TC-002764.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002765 |  | PASS | step 1: test_data/TD-TC-002765.step1.purchase.json; step 2: test_data/TD-TC-002765.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002766 |  | PASS | step 1: test_data/TD-TC-002766.step1.purchase.json; step 2: test_data/TD-TC-002766.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002767 |  | PASS | step 1: test_data/TD-TC-002767.step1.purchase.json; step 2: test_data/TD-TC-002767.step2.timeout-reversal.json; step 3: test_data/TD-TC-002767.step3.timeout-reversal.json; step 4: test_data/TD-TC-002767.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002768 |  | PASS | step 1: test_data/TD-TC-002768.step1.purchase.json; step 2: test_data/TD-TC-002768.step2.reversal.json; step 3: test_data/TD-TC-002768.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002769 |  | PASS | step 1: test_data/TD-TC-002769.step1.purchase.json; step 2: test_data/TD-TC-002769.step2.timeout-reversal.json; step 3: test_data/TD-TC-002769.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002770 |  | PASS | step 1: test_data/TD-TC-002770.step1.purchase.json; step 2: test_data/TD-TC-002770.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002772 |  | PASS | test_data/TD-TC-002772.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002773 |  | PASS | test_data/TD-TC-002773.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002774 |  | PASS | test_data/TD-TC-002774.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-003367 |  | PASS | test_data/TD-TC-003367.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@MCC_5542 | business_scenario | request | TC-003363 |  | PASS | test_data/TD-TC-003363.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-003289 |  | PASS | test_data/TD-TC-003289.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-003291 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-003292 |  | PASS | step 1: test_data/TD-TC-003292.step1.purchase.json; step 2: test_data/TD-TC-003292.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-003294 |  | PASS | test_data/TD-TC-003294.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002912 |  | PASS | test_data/TD-TC-002912.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002914 |  | PASS | test_data/TD-TC-002914.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002915 |  | PASS | test_data/TD-TC-002915.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002916 |  | PASS | test_data/TD-TC-002916.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002917 |  | PASS | test_data/TD-TC-002917.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002919 |  | PASS | test_data/TD-TC-002919.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002920 |  | PASS | test_data/TD-TC-002920.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002926 |  | PASS | test_data/TD-TC-002926.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002927 |  | PASS | test_data/TD-TC-002927.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002928 |  | PASS | test_data/TD-TC-002928.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002929 |  | PASS | test_data/TD-TC-002929.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002930 |  | REJECT | test_data/TD-TC-002930.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002931 |  | REJECT | test_data/TD-TC-002931.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002932 |  | PASS | test_data/TD-TC-002932.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002933 |  | PASS | test_data/TD-TC-002933.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002934 |  | PASS | test_data/TD-TC-002934.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002935 |  | PASS | step 1: test_data/TD-TC-002935.step1.purchase.json; step 2: test_data/TD-TC-002935.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002936 |  | PASS | step 1: test_data/TD-TC-002936.step1.purchase.json; step 2: test_data/TD-TC-002936.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002937 |  | PASS | step 1: test_data/TD-TC-002937.step1.purchase.json; step 2: test_data/TD-TC-002937.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002938 |  | PASS | step 1: test_data/TD-TC-002938.step1.purchase.json; step 2: test_data/TD-TC-002938.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002939 |  | PASS | step 1: test_data/TD-TC-002939.step1.purchase.json; step 2: test_data/TD-TC-002939.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002940 |  | PASS | step 1: test_data/TD-TC-002940.step1.purchase.json; step 2: test_data/TD-TC-002940.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002941 |  | PASS | step 1: test_data/TD-TC-002941.step1.purchase.json; step 2: test_data/TD-TC-002941.step2.timeout-reversal.json; step 3: test_data/TD-TC-002941.step3.timeout-reversal.json; step 4: test_data/TD-TC-002941.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002942 |  | PASS | step 1: test_data/TD-TC-002942.step1.purchase.json; step 2: test_data/TD-TC-002942.step2.reversal.json; step 3: test_data/TD-TC-002942.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002943 |  | PASS | step 1: test_data/TD-TC-002943.step1.purchase.json; step 2: test_data/TD-TC-002943.step2.timeout-reversal.json; step 3: test_data/TD-TC-002943.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002944 |  | PASS | step 1: test_data/TD-TC-002944.step1.purchase.json; step 2: test_data/TD-TC-002944.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002946 |  | PASS | test_data/TD-TC-002946.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002947 |  | PASS | test_data/TD-TC-002947.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002948 |  | PASS | test_data/TD-TC-002948.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002778 |  | PASS | test_data/TD-TC-002778.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002780 |  | PASS | test_data/TD-TC-002780.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002781 |  | PASS | test_data/TD-TC-002781.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002782 |  | PASS | test_data/TD-TC-002782.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002783 |  | PASS | test_data/TD-TC-002783.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002785 |  | PASS | test_data/TD-TC-002785.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002786 |  | PASS | test_data/TD-TC-002786.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002792 |  | PASS | test_data/TD-TC-002792.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002793 |  | PASS | test_data/TD-TC-002793.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002794 |  | PASS | test_data/TD-TC-002794.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002795 |  | PASS | test_data/TD-TC-002795.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002796 |  | PASS | test_data/TD-TC-002796.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002797 |  | REJECT | test_data/TD-TC-002797.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002798 |  | REJECT | test_data/TD-TC-002798.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002799 |  | PASS | test_data/TD-TC-002799.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002800 |  | PASS | test_data/TD-TC-002800.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002801 |  | PASS | test_data/TD-TC-002801.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002802 |  | PASS | test_data/TD-TC-002802.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002803 |  | PASS | test_data/TD-TC-002803.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002804 |  | PASS | step 1: test_data/TD-TC-002804.step1.purchase.json; step 2: test_data/TD-TC-002804.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002805 |  | PASS | step 1: test_data/TD-TC-002805.step1.purchase.json; step 2: test_data/TD-TC-002805.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002806 |  | PASS | step 1: test_data/TD-TC-002806.step1.purchase.json; step 2: test_data/TD-TC-002806.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002807 |  | PASS | step 1: test_data/TD-TC-002807.step1.purchase.json; step 2: test_data/TD-TC-002807.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002808 |  | PASS | step 1: test_data/TD-TC-002808.step1.purchase.json; step 2: test_data/TD-TC-002808.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002809 |  | PASS | step 1: test_data/TD-TC-002809.step1.purchase.json; step 2: test_data/TD-TC-002809.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002810 |  | PASS | step 1: test_data/TD-TC-002810.step1.purchase.json; step 2: test_data/TD-TC-002810.step2.timeout-reversal.json; step 3: test_data/TD-TC-002810.step3.timeout-reversal.json; step 4: test_data/TD-TC-002810.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002811 |  | PASS | step 1: test_data/TD-TC-002811.step1.purchase.json; step 2: test_data/TD-TC-002811.step2.reversal.json; step 3: test_data/TD-TC-002811.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002812 |  | PASS | step 1: test_data/TD-TC-002812.step1.purchase.json; step 2: test_data/TD-TC-002812.step2.timeout-reversal.json; step 3: test_data/TD-TC-002812.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002813 |  | PASS | step 1: test_data/TD-TC-002813.step1.purchase.json; step 2: test_data/TD-TC-002813.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002815 |  | PASS | test_data/TD-TC-002815.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002816 |  | PASS | test_data/TD-TC-002816.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002817 |  | PASS | test_data/TD-TC-002817.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002821 |  | PASS | test_data/TD-TC-002821.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002831 |  | PASS | test_data/TD-TC-002831.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003295 |  | PASS | test_data/TD-TC-003295.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003297 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003298 |  | PASS | step 1: test_data/TD-TC-003298.step1.purchase.json; step 2: test_data/TD-TC-003298.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-003300 |  | PASS | test_data/TD-TC-003300.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002872 |  | PASS | test_data/TD-TC-002872.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002874 |  | PASS | test_data/TD-TC-002874.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002875 |  | PASS | test_data/TD-TC-002875.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002876 |  | PASS | test_data/TD-TC-002876.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002877 |  | PASS | test_data/TD-TC-002877.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002879 |  | PASS | test_data/TD-TC-002879.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002880 |  | PASS | test_data/TD-TC-002880.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002886 |  | PASS | test_data/TD-TC-002886.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002887 |  | PASS | test_data/TD-TC-002887.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002888 |  | PASS | test_data/TD-TC-002888.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002889 |  | PASS | test_data/TD-TC-002889.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002890 |  | REJECT | test_data/TD-TC-002890.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002891 |  | REJECT | test_data/TD-TC-002891.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002892 |  | PASS | test_data/TD-TC-002892.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002893 |  | PASS | test_data/TD-TC-002893.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002894 |  | PASS | test_data/TD-TC-002894.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002895 |  | PASS | step 1: test_data/TD-TC-002895.step1.purchase.json; step 2: test_data/TD-TC-002895.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002896 |  | PASS | step 1: test_data/TD-TC-002896.step1.purchase.json; step 2: test_data/TD-TC-002896.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002897 |  | PASS | step 1: test_data/TD-TC-002897.step1.purchase.json; step 2: test_data/TD-TC-002897.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002898 |  | PASS | step 1: test_data/TD-TC-002898.step1.purchase.json; step 2: test_data/TD-TC-002898.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002899 |  | PASS | step 1: test_data/TD-TC-002899.step1.purchase.json; step 2: test_data/TD-TC-002899.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002900 |  | PASS | step 1: test_data/TD-TC-002900.step1.purchase.json; step 2: test_data/TD-TC-002900.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002901 |  | PASS | step 1: test_data/TD-TC-002901.step1.purchase.json; step 2: test_data/TD-TC-002901.step2.timeout-reversal.json; step 3: test_data/TD-TC-002901.step3.timeout-reversal.json; step 4: test_data/TD-TC-002901.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002902 |  | PASS | step 1: test_data/TD-TC-002902.step1.purchase.json; step 2: test_data/TD-TC-002902.step2.reversal.json; step 3: test_data/TD-TC-002902.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002903 |  | PASS | step 1: test_data/TD-TC-002903.step1.purchase.json; step 2: test_data/TD-TC-002903.step2.timeout-reversal.json; step 3: test_data/TD-TC-002903.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002904 |  | PASS | step 1: test_data/TD-TC-002904.step1.purchase.json; step 2: test_data/TD-TC-002904.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002906 |  | PASS | test_data/TD-TC-002906.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002907 |  | PASS | test_data/TD-TC-002907.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL | business_scenario | request | TC-002908 |  | PASS | test_data/TD-TC-002908.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003232 |  | PASS | test_data/TD-TC-003232.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003233 |  | PASS | step 1: test_data/TD-TC-003233.step1.return.json; step 2: test_data/TD-TC-003233.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003234 |  | PASS | step 1: test_data/TD-TC-003234.step1.return.json; step 2: test_data/TD-TC-003234.step2.void-return.json; step 3: test_data/TD-TC-003234.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003235 |  | PASS | step 1: test_data/TD-TC-003235.step1.return.json; step 2: test_data/TD-TC-003235.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-003236 |  | PASS | test_data/TD-TC-003236.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-003252 |  | PASS | test_data/TD-TC-003252.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-003253 |  | PASS | step 1: test_data/TD-TC-003253.step1.return.json; step 2: test_data/TD-TC-003253.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-003254 |  | PASS | step 1: test_data/TD-TC-003254.step1.return.json; step 2: test_data/TD-TC-003254.step2.void-return.json; step 3: test_data/TD-TC-003254.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-003255 |  | PASS | step 1: test_data/TD-TC-003255.step1.return.json; step 2: test_data/TD-TC-003255.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-003256 |  | PASS | test_data/TD-TC-003256.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CREDENTIAL_ON_FILE | business_scenario | request | TC-003247 |  | PASS | test_data/TD-TC-003247.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CREDENTIAL_ON_FILE | business_scenario | request | TC-003248 |  | PASS | step 1: test_data/TD-TC-003248.step1.return.json; step 2: test_data/TD-TC-003248.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CREDENTIAL_ON_FILE | business_scenario | request | TC-003249 |  | PASS | step 1: test_data/TD-TC-003249.step1.return.json; step 2: test_data/TD-TC-003249.step2.void-return.json; step 3: test_data/TD-TC-003249.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CREDENTIAL_ON_FILE | business_scenario | request | TC-003250 |  | PASS | step 1: test_data/TD-TC-003250.step1.return.json; step 2: test_data/TD-TC-003250.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CREDENTIAL_ON_FILE | business_scenario | request | TC-003251 |  | PASS | test_data/TD-TC-003251.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACT | business_scenario | request | TC-003215 |  | PASS | test_data/TD-TC-003215.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACT | business_scenario | request | TC-003216 |  | PASS | step 1: test_data/TD-TC-003216.step1.return.json; step 2: test_data/TD-TC-003216.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACT | business_scenario | request | TC-003217 |  | PASS | step 1: test_data/TD-TC-003217.step1.return.json; step 2: test_data/TD-TC-003217.step2.void-return.json; step 3: test_data/TD-TC-003217.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACT | business_scenario | request | TC-003218 |  | PASS | step 1: test_data/TD-TC-003218.step1.return.json; step 2: test_data/TD-TC-003218.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACT | business_scenario | request | TC-003219 |  | PASS | test_data/TD-TC-003219.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACT | business_scenario | request | TC-003220 |  | PASS | test_data/TD-TC-003220.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACT | business_scenario | request | TC-003371 |  | PASS | test_data/TD-TC-003371.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-003221 |  | PASS | test_data/TD-TC-003221.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-003222 |  | PASS | step 1: test_data/TD-TC-003222.step1.return.json; step 2: test_data/TD-TC-003222.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-003223 |  | PASS | step 1: test_data/TD-TC-003223.step1.return.json; step 2: test_data/TD-TC-003223.step2.void-return.json; step 3: test_data/TD-TC-003223.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-003224 |  | PASS | step 1: test_data/TD-TC-003224.step1.return.json; step 2: test_data/TD-TC-003224.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-003225 |  | PASS | test_data/TD-TC-003225.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-003226 |  | PASS | test_data/TD-TC-003226.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-003365 |  | PASS | test_data/TD-TC-003365.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_FALLBACK | business_scenario | request | TC-003242 |  | PASS | test_data/TD-TC-003242.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_FALLBACK | business_scenario | request | TC-003243 |  | PASS | step 1: test_data/TD-TC-003243.step1.return.json; step 2: test_data/TD-TC-003243.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_FALLBACK | business_scenario | request | TC-003244 |  | PASS | step 1: test_data/TD-TC-003244.step1.return.json; step 2: test_data/TD-TC-003244.step2.void-return.json; step 3: test_data/TD-TC-003244.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_FALLBACK | business_scenario | request | TC-003245 |  | PASS | step 1: test_data/TD-TC-003245.step1.return.json; step 2: test_data/TD-TC-003245.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_FALLBACK | business_scenario | request | TC-003246 |  | PASS | test_data/TD-TC-003246.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MAGSTRIPE | business_scenario | request | TC-003227 |  | PASS | test_data/TD-TC-003227.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MAGSTRIPE | business_scenario | request | TC-003228 |  | PASS | step 1: test_data/TD-TC-003228.step1.return.json; step 2: test_data/TD-TC-003228.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MAGSTRIPE | business_scenario | request | TC-003229 |  | PASS | step 1: test_data/TD-TC-003229.step1.return.json; step 2: test_data/TD-TC-003229.step2.void-return.json; step 3: test_data/TD-TC-003229.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MAGSTRIPE | business_scenario | request | TC-003230 |  | PASS | step 1: test_data/TD-TC-003230.step1.return.json; step 2: test_data/TD-TC-003230.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MAGSTRIPE | business_scenario | request | TC-003231 |  | PASS | test_data/TD-TC-003231.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MANUAL | business_scenario | request | TC-003237 |  | PASS | test_data/TD-TC-003237.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MANUAL | business_scenario | request | TC-003238 |  | PASS | step 1: test_data/TD-TC-003238.step1.return.json; step 2: test_data/TD-TC-003238.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MANUAL | business_scenario | request | TC-003239 |  | PASS | step 1: test_data/TD-TC-003239.step1.return.json; step 2: test_data/TD-TC-003239.step2.void-return.json; step 3: test_data/TD-TC-003239.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MANUAL | business_scenario | request | TC-003240 |  | PASS | step 1: test_data/TD-TC-003240.step1.return.json; step 2: test_data/TD-TC-003240.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MANUAL | business_scenario | request | TC-003241 |  | PASS | test_data/TD-TC-003241.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MANUAL | business_scenario | request | TC-003366 |  | PASS | test_data/TD-TC-003366.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B3CFE745 | BUYPASS ATL105 Discover Network Credit | TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-B3CFE745 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Discover Network Credit
Segment `UNMAPPED` · Source page 511 · Derivation `business_requirement`

- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003107** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe — TC-003107 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003107.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003108** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe — TC-003108 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003108.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003109** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe — TC-003109 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003109.step1.auth-only.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003109.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003109.step2.cancellation.json`
  - **TC-003110** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe — TC-003110 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003110.step1.auth-only.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003110.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003110.step2.completion.json`
  - **TC-003111** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe — TC-003111 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003111.step1.auth-only.json` — 3 segments, 87 elements (31 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003111.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003111.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-003111.step3.reversal.json`
  - **TC-003112** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe — TC-003112 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003112.step1.auth-only.json` — 3 segments, 84 elements (29 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003112.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003112.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003112.step3.timeout-reversal.json`
  - **TC-003113** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe — TC-003113 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003113.step1.auth-only.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003113.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003113.step2.completion.json`
  - **TC-003114** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe — TC-003114 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003114.step1.auth-only.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003114.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003114.step2.completion.json`
  - **TC-003115** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe — TC-003115 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003115.step1.auth-only.json` — 3 segments, 57 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003115.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003115.step2.cancellation.json`
  - **TC-003116** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe — TC-003116 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003116.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003116.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-003116.step2.split-tender.json`
  - **TC-003117** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe — TC-003117 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003117.step1.auth-only.json` — 3 segments, 87 elements (31 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003117.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003117.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-003117.step3.cancellation.json`
  - **TC-003118** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe — TC-003118 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003118.step1.auth-only.json` — 4 segments, 71 elements (25 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003118.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003118.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003118.step3.totals.json`
  - **TC-003119** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe — TC-003119 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003119.step1.auth-only.json` — 4 segments, 74 elements (30 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003119.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003119.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003119.step3.totals.json`
  - **TC-003120** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe — TC-003120 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003120.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003120.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003120.step2.totals.json`
  - **TC-003121** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe — TC-003121 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003121.step1.auth-only.json` — 3 segments, 57 elements (20 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003121.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003121.step2.completion.json`
  - **TC-003122** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe — TC-003122 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003122.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003344** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe — TC-003344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003344.json` — 4 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-003345** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe — TC-003345 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003345.step1.auth-only.json` — 4 segments, 75 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003345.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003345.step2.cancellation.json`
  - **TC-003346** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe — TC-003346 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003346.step1.auth-only.json` — 4 segments, 75 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003346.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003346.step2.completion.json`
  - **TC-003347** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe — TC-003347 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003347.step1.auth-only.json` — 4 segments, 111 elements (29 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003347.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003347.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003347.step3.timeout-reversal.json`
  - **TC-003348** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe — TC-003348 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003348.step1.auth-only.json` — 4 segments, 75 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003348.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003348.step2.completion.json`
  - **TC-003349** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe — TC-003349 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003349.step1.auth-only.json` — 4 segments, 75 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003349.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003349.step2.completion.json`
  - **TC-003350** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe — TC-003350 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003350.step1.auth-only.json` — 4 segments, 75 elements (24 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003350.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003350.step2.cancellation.json`
  - **TC-003351** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe — TC-003351 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003351.step1.auth-only.json` — 4 segments, 71 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003351.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-003351.step2.split-tender.json`
  - **TC-003352** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe — TC-003352 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003352.step1.auth-only.json` — 4 segments, 114 elements (31 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003352.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003352.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-003352.step3.cancellation.json`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003171** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device — TC-003171 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003171.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003172** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device — TC-003172 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003172.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003173** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device — TC-003173 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003173.step1.auth-only.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003173.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003173.step2.cancellation.json`
  - **TC-003174** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device — TC-003174 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003174.step1.auth-only.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003174.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003174.step2.completion.json`
  - **TC-003175** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device — TC-003175 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003175.step1.auth-only.json` — 3 segments, 87 elements (31 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003175.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003175.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-003175.step3.reversal.json`
  - **TC-003176** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device — TC-003176 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003176.step1.auth-only.json` — 3 segments, 84 elements (29 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003176.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003176.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003176.step3.timeout-reversal.json`
  - **TC-003177** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device — TC-003177 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003177.step1.auth-only.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003177.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003177.step2.completion.json`
  - **TC-003178** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device — TC-003178 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003178.step1.auth-only.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003178.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003178.step2.completion.json`
  - **TC-003179** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device — TC-003179 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003179.step1.auth-only.json` — 3 segments, 57 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003179.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003179.step2.cancellation.json`
  - **TC-003180** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device — TC-003180 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003180.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003180.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-003180.step2.split-tender.json`
  - **TC-003181** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device — TC-003181 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003181.step1.auth-only.json` — 3 segments, 87 elements (31 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003181.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003181.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-003181.step3.cancellation.json`
  - **TC-003182** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device — TC-003182 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003182.step1.auth-only.json` — 4 segments, 71 elements (25 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003182.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003182.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003182.step3.totals.json`
  - **TC-003183** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device — TC-003183 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003183.step1.auth-only.json` — 4 segments, 74 elements (30 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003183.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003183.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003183.step3.totals.json`
  - **TC-003184** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device — TC-003184 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003184.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003184.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003184.step2.totals.json`
  - **TC-003185** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device — TC-003185 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003185.step1.auth-only.json` — 3 segments, 57 elements (20 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003185.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003185.step2.completion.json`
  - **TC-003186** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device — TC-003186 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003186.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003353** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device — TC-003353 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003353.json` — 4 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-003354** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device — TC-003354 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003354.step1.auth-only.json` — 4 segments, 75 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003354.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003354.step2.cancellation.json`
  - **TC-003355** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device — TC-003355 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003355.step1.auth-only.json` — 4 segments, 75 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003355.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003355.step2.completion.json`
  - **TC-003356** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device — TC-003356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003356.step1.auth-only.json` — 4 segments, 111 elements (29 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003356.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003356.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003356.step3.timeout-reversal.json`
  - **TC-003357** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device — TC-003357 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003357.step1.auth-only.json` — 4 segments, 75 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003357.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003357.step2.completion.json`
  - **TC-003358** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device — TC-003358 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003358.step1.auth-only.json` — 4 segments, 75 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003358.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003358.step2.completion.json`
  - **TC-003359** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device — TC-003359 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003359.step1.auth-only.json` — 4 segments, 75 elements (24 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003359.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003359.step2.cancellation.json`
  - **TC-003360** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device — TC-003360 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003360.step1.auth-only.json` — 4 segments, 71 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003360.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-003360.step2.split-tender.json`
  - **TC-003361** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device — TC-003361 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003361.step1.auth-only.json` — 4 segments, 114 elements (31 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003361.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003361.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-003361.step3.cancellation.json`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-CREDENTIAL_ON_FILE** — BUYPASS ATL105 Discover Network Credit Authorization Only – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003155** — BUYPASS ATL105 Discover Network Credit Authorization Only – Credential on File — TC-003155 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003155.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-003156** — BUYPASS ATL105 Discover Network Credit Authorization Only – Credential on File — TC-003156 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003156.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-003157** — BUYPASS ATL105 Discover Network Credit Authorization Only – Credential on File — TC-003157 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003157.step1.auth-only.json` — 3 segments, 75 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003157.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003157.step2.cancellation.json`
  - **TC-003158** — BUYPASS ATL105 Discover Network Credit Authorization Only – Credential on File — TC-003158 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003158.step1.auth-only.json` — 3 segments, 75 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003158.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003158.step2.completion.json`
  - **TC-003159** — BUYPASS ATL105 Discover Network Credit Authorization Only – Credential on File — TC-003159 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003159.step1.auth-only.json` — 3 segments, 114 elements (31 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003159.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003159.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-003159.step3.reversal.json`
  - **TC-003160** — BUYPASS ATL105 Discover Network Credit Authorization Only – Credential on File — TC-003160 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003160.step1.auth-only.json` — 3 segments, 111 elements (29 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003160.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003160.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003160.step3.timeout-reversal.json`
  - **TC-003161** — BUYPASS ATL105 Discover Network Credit Authorization Only – Credential on File — TC-003161 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003161.step1.auth-only.json` — 3 segments, 75 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003161.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003161.step2.completion.json`
  - **TC-003162** — BUYPASS ATL105 Discover Network Credit Authorization Only – Credential on File — TC-003162 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003162.step1.auth-only.json` — 3 segments, 75 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003162.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003162.step2.completion.json`
  - **TC-003163** — BUYPASS ATL105 Discover Network Credit Authorization Only – Credential on File — TC-003163 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003163.step1.auth-only.json` — 3 segments, 75 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003163.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003163.step2.cancellation.json`
  - **TC-003164** — BUYPASS ATL105 Discover Network Credit Authorization Only – Credential on File — TC-003164 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003164.step1.auth-only.json` — 3 segments, 71 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003164.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-003164.step2.split-tender.json`
  - **TC-003165** — BUYPASS ATL105 Discover Network Credit Authorization Only – Credential on File — TC-003165 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003165.step1.auth-only.json` — 3 segments, 114 elements (31 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003165.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003165.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-003165.step3.cancellation.json`
  - **TC-003166** — BUYPASS ATL105 Discover Network Credit Authorization Only – Credential on File — TC-003166 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003166.step1.auth-only.json` — 4 segments, 89 elements (25 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003166.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003166.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003166.step3.totals.json`
  - **TC-003167** — BUYPASS ATL105 Discover Network Credit Authorization Only – Credential on File — TC-003167 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003167.step1.auth-only.json` — 4 segments, 92 elements (30 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003167.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003167.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003167.step3.totals.json`
  - **TC-003168** — BUYPASS ATL105 Discover Network Credit Authorization Only – Credential on File — TC-003168 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003168.step1.auth-only.json` — 4 segments, 53 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003168.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003168.step2.totals.json`
  - **TC-003169** — BUYPASS ATL105 Discover Network Credit Authorization Only – Credential on File — TC-003169 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003169.step1.auth-only.json` — 3 segments, 75 elements (20 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003169.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003169.step2.completion.json`
  - **TC-003170** — BUYPASS ATL105 Discover Network Credit Authorization Only – Credential on File — TC-003170 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003170.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003053** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003053 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003053.json` — 4 segments, 39 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003054** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003054 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003054.json` — 4 segments, 42 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003055** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003055 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003055.step1.auth-only.json` — 4 segments, 69 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003055.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003055.step2.cancellation.json`
  - **TC-003056** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003056 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003056.step1.auth-only.json` — 4 segments, 69 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003056.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003056.step2.completion.json`
  - **TC-003057** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003057 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003057.step1.auth-only.json` — 4 segments, 99 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003057.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003057.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-003057.step3.reversal.json`
  - **TC-003058** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003058 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003058.step1.auth-only.json` — 4 segments, 96 elements (34 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003058.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003058.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003058.step3.timeout-reversal.json`
  - **TC-003059** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003059 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003059.step1.auth-only.json` — 4 segments, 69 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003059.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003059.step2.completion.json`
  - **TC-003060** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003060 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003060.step1.auth-only.json` — 4 segments, 69 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003060.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003060.step2.completion.json`
  - **TC-003061** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003061 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003061.step1.auth-only.json` — 4 segments, 69 elements (26 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003061.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003061.step2.cancellation.json`
  - **TC-003062** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003062 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003062.step1.auth-only.json` — 4 segments, 77 elements (28 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003062.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-003062.step2.split-tender.json`
  - **TC-003063** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003063 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003063.step1.auth-only.json` — 4 segments, 72 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003063.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003063.step2.completion.json`
  - **TC-003064** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003064 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003064.step1.auth-only.json` — 4 segments, 72 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003064.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003064.step2.completion.json`
  - **TC-003065** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003065 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003065.step1.auth-only.json` — 4 segments, 99 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003065.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003065.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-003065.step3.cancellation.json`
  - **TC-003066** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003066 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003066.step1.auth-only.json` — 5 segments, 83 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003066.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003066.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003066.step3.totals.json`
  - **TC-003067** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003067 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003067.step1.auth-only.json` — 5 segments, 86 elements (35 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003067.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003067.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003067.step3.totals.json`
  - **TC-003068** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003068 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003068.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003068.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003068.step2.totals.json`
  - **TC-003069** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003069 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003069.json` — 4 segments, 39 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003070** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003070 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003070.step1.auth-only.json` — 4 segments, 69 elements (25 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003070.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003070.step2.completion.json`
  - **TC-003071** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003071 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003071.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003313** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003313 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003313.json` — 5 segments, 48 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-003314** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003314 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003314.step1.auth-only.json` — 5 segments, 87 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003314.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003314.step2.cancellation.json`
  - **TC-003315** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003315 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003315.step1.auth-only.json` — 5 segments, 87 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003315.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003315.step2.completion.json`
  - **TC-003316** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003316 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003316.step1.auth-only.json` — 5 segments, 123 elements (34 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003316.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003316.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003316.step3.timeout-reversal.json`
  - **TC-003317** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003317 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003317.step1.auth-only.json` — 5 segments, 87 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003317.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003317.step2.completion.json`
  - **TC-003318** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003318 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003318.step1.auth-only.json` — 5 segments, 87 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003318.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003318.step2.completion.json`
  - **TC-003319** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003319 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003319.step1.auth-only.json` — 5 segments, 87 elements (29 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003319.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003319.step2.cancellation.json`
  - **TC-003320** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003320 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003320.step1.auth-only.json` — 5 segments, 95 elements (31 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003320.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-003320.step2.split-tender.json`
  - **TC-003321** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003321 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003321.step1.auth-only.json` — 5 segments, 90 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003321.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003321.step2.completion.json`
  - **TC-003322** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003322 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003322.step1.auth-only.json` — 5 segments, 90 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003322.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003322.step2.completion.json`
  - **TC-003323** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip — TC-003323 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003323.step1.auth-only.json` — 5 segments, 126 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003323.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003323.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-003323.step3.cancellation.json`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACT@UTILITIES-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003072** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003072 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003072.json` — 4 segments, 39 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003073** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003073 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003073.json` — 4 segments, 42 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003074** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003074 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003074.step1.auth-only.json` — 4 segments, 69 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003074.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003074.step2.cancellation.json`
  - **TC-003075** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003075 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003075.step1.auth-only.json` — 4 segments, 69 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003075.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003075.step2.completion.json`
  - **TC-003076** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003076 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003076.step1.auth-only.json` — 4 segments, 99 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003076.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003076.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-003076.step3.reversal.json`
  - **TC-003077** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003077 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003077.step1.auth-only.json` — 4 segments, 96 elements (34 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003077.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003077.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003077.step3.timeout-reversal.json`
  - **TC-003078** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003078 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003078.step1.auth-only.json` — 4 segments, 69 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003078.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003078.step2.completion.json`
  - **TC-003079** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003079 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003079.step1.auth-only.json` — 4 segments, 69 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003079.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003079.step2.completion.json`
  - **TC-003080** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003080 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003080.step1.auth-only.json` — 4 segments, 69 elements (26 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003080.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003080.step2.cancellation.json`
  - **TC-003081** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003081 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003081.step1.auth-only.json` — 4 segments, 77 elements (28 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003081.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-003081.step2.split-tender.json`
  - **TC-003082** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003082 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003082.step1.auth-only.json` — 4 segments, 72 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003082.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003082.step2.completion.json`
  - **TC-003083** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003083 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003083.step1.auth-only.json` — 4 segments, 72 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003083.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003083.step2.completion.json`
  - **TC-003084** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003084 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003084.step1.auth-only.json` — 4 segments, 99 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003084.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003084.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-003084.step3.cancellation.json`
  - **TC-003085** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003085 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003085.step1.auth-only.json` — 5 segments, 83 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003085.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003085.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003085.step3.totals.json`
  - **TC-003086** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003086 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003086.step1.auth-only.json` — 5 segments, 86 elements (35 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003086.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003086.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003086.step3.totals.json`
  - **TC-003087** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003087 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003087.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003087.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003087.step2.totals.json`
  - **TC-003088** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003088 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003088.json` — 4 segments, 39 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003089** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003089 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003089.step1.auth-only.json` — 4 segments, 69 elements (25 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003089.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003089.step2.completion.json`
  - **TC-003090** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003090 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003090.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003364** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003364 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003364.json` — 4 segments, 31 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-003370** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003370 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003370.json` — 4 segments, 33 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAA#` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003324** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003324 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003324.json` — 5 segments, 48 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-003325** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003325 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003325.step1.auth-only.json` — 5 segments, 87 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003325.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003325.step2.cancellation.json`
  - **TC-003326** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003326 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003326.step1.auth-only.json` — 5 segments, 87 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003326.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003326.step2.completion.json`
  - **TC-003327** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003327 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003327.step1.auth-only.json` — 5 segments, 123 elements (34 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003327.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003327.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003327.step3.timeout-reversal.json`
  - **TC-003328** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003328 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003328.step1.auth-only.json` — 5 segments, 87 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003328.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003328.step2.completion.json`
  - **TC-003329** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003329 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003329.step1.auth-only.json` — 5 segments, 87 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003329.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003329.step2.completion.json`
  - **TC-003330** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003330 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003330.step1.auth-only.json` — 5 segments, 87 elements (29 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003330.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003330.step2.cancellation.json`
  - **TC-003331** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003331 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003331.step1.auth-only.json` — 5 segments, 95 elements (31 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003331.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-003331.step2.split-tender.json`
  - **TC-003332** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003332 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003332.step1.auth-only.json` — 5 segments, 90 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003332.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003332.step2.completion.json`
  - **TC-003333** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003333 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003333.step1.auth-only.json` — 5 segments, 90 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003333.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003333.step2.completion.json`
  - **TC-003334** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip — TC-003334 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003334.step1.auth-only.json` — 5 segments, 126 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003334.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003334.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-003334.step3.cancellation.json`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003139** — BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback — TC-003139 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003139.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-003140** — BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback — TC-003140 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003140.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-003141** — BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback — TC-003141 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003141.step1.auth-only.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003141.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003141.step2.cancellation.json`
  - **TC-003142** — BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback — TC-003142 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003142.step1.auth-only.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003142.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003142.step2.completion.json`
  - **TC-003143** — BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback — TC-003143 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003143.step1.auth-only.json` — 3 segments, 87 elements (31 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003143.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003143.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-003143.step3.reversal.json`
  - **TC-003144** — BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback — TC-003144 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003144.step1.auth-only.json` — 3 segments, 84 elements (29 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003144.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003144.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003144.step3.timeout-reversal.json`
  - **TC-003145** — BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback — TC-003145 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003145.step1.auth-only.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003145.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003145.step2.completion.json`
  - **TC-003146** — BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback — TC-003146 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003146.step1.auth-only.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003146.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003146.step2.completion.json`
  - **TC-003147** — BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback — TC-003147 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003147.step1.auth-only.json` — 3 segments, 57 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003147.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003147.step2.cancellation.json`
  - **TC-003148** — BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback — TC-003148 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003148.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003148.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-003148.step2.split-tender.json`
  - **TC-003149** — BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback — TC-003149 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003149.step1.auth-only.json` — 3 segments, 87 elements (31 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003149.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003149.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-003149.step3.cancellation.json`
  - **TC-003150** — BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback — TC-003150 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003150.step1.auth-only.json` — 4 segments, 71 elements (25 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003150.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003150.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003150.step3.totals.json`
  - **TC-003151** — BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback — TC-003151 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003151.step1.auth-only.json` — 4 segments, 74 elements (30 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003151.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003151.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003151.step3.totals.json`
  - **TC-003152** — BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback — TC-003152 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003152.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003152.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003152.step2.totals.json`
  - **TC-003153** — BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback — TC-003153 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003153.step1.auth-only.json` — 3 segments, 57 elements (20 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003153.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003153.step2.completion.json`
  - **TC-003154** — BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback — TC-003154 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003154.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003091** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe — TC-003091 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003091.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003092** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe — TC-003092 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003092.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003093** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe — TC-003093 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003093.step1.auth-only.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003093.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003093.step2.cancellation.json`
  - **TC-003094** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe — TC-003094 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003094.step1.auth-only.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003094.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003094.step2.completion.json`
  - **TC-003095** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe — TC-003095 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003095.step1.auth-only.json` — 3 segments, 87 elements (31 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003095.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003095.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-003095.step3.reversal.json`
  - **TC-003096** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe — TC-003096 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003096.step1.auth-only.json` — 3 segments, 84 elements (29 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003096.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003096.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003096.step3.timeout-reversal.json`
  - **TC-003097** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe — TC-003097 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003097.step1.auth-only.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003097.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003097.step2.completion.json`
  - **TC-003098** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe — TC-003098 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003098.step1.auth-only.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003098.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003098.step2.completion.json`
  - **TC-003099** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe — TC-003099 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003099.step1.auth-only.json` — 3 segments, 57 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003099.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003099.step2.cancellation.json`
  - **TC-003100** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe — TC-003100 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003100.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003100.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-003100.step2.split-tender.json`
  - **TC-003101** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe — TC-003101 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003101.step1.auth-only.json` — 3 segments, 87 elements (31 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003101.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003101.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-003101.step3.cancellation.json`
  - **TC-003102** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe — TC-003102 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003102.step1.auth-only.json` — 4 segments, 71 elements (25 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003102.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003102.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003102.step3.totals.json`
  - **TC-003103** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe — TC-003103 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003103.step1.auth-only.json` — 4 segments, 74 elements (30 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003103.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003103.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003103.step3.totals.json`
  - **TC-003104** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe — TC-003104 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003104.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003104.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003104.step2.totals.json`
  - **TC-003105** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe — TC-003105 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003105.step1.auth-only.json` — 3 segments, 57 elements (20 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003105.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003105.step2.completion.json`
  - **TC-003106** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe — TC-003106 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003106.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003335** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe — TC-003335 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003335.json` — 4 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-003336** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe — TC-003336 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003336.step1.auth-only.json` — 4 segments, 75 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003336.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003336.step2.cancellation.json`
  - **TC-003337** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe — TC-003337 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003337.step1.auth-only.json` — 4 segments, 75 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003337.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003337.step2.completion.json`
  - **TC-003338** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe — TC-003338 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003338.step1.auth-only.json` — 4 segments, 111 elements (29 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003338.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003338.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003338.step3.timeout-reversal.json`
  - **TC-003339** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe — TC-003339 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003339.step1.auth-only.json` — 4 segments, 75 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003339.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003339.step2.completion.json`
  - **TC-003340** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe — TC-003340 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003340.step1.auth-only.json` — 4 segments, 75 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003340.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003340.step2.completion.json`
  - **TC-003341** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe — TC-003341 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003341.step1.auth-only.json` — 4 segments, 75 elements (24 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003341.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003341.step2.cancellation.json`
  - **TC-003342** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe — TC-003342 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003342.step1.auth-only.json` — 4 segments, 71 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003342.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-003342.step2.split-tender.json`
  - **TC-003343** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe — TC-003343 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003343.step1.auth-only.json` — 4 segments, 114 elements (31 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003343.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003343.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-003343.step3.cancellation.json`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MAGSTRIPE@UTILITIES-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL** — BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003123** — BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed — TC-003123 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003123.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-003124** — BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed — TC-003124 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003124.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-003125** — BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed — TC-003125 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003125.step1.auth-only.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003125.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003125.step2.cancellation.json`
  - **TC-003126** — BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed — TC-003126 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003126.step1.auth-only.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003126.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003126.step2.completion.json`
  - **TC-003127** — BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed — TC-003127 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003127.step1.auth-only.json` — 3 segments, 87 elements (31 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003127.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003127.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-003127.step3.reversal.json`
  - **TC-003128** — BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed — TC-003128 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003128.step1.auth-only.json` — 3 segments, 84 elements (29 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003128.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003128.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003128.step3.timeout-reversal.json`
  - **TC-003129** — BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed — TC-003129 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003129.step1.auth-only.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003129.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003129.step2.completion.json`
  - **TC-003130** — BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed — TC-003130 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003130.step1.auth-only.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003130.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003130.step2.completion.json`
  - **TC-003131** — BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed — TC-003131 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003131.step1.auth-only.json` — 3 segments, 57 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003131.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003131.step2.cancellation.json`
  - **TC-003132** — BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed — TC-003132 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003132.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003132.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-003132.step2.split-tender.json`
  - **TC-003133** — BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed — TC-003133 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003133.step1.auth-only.json` — 3 segments, 87 elements (31 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003133.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003133.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-003133.step3.cancellation.json`
  - **TC-003134** — BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed — TC-003134 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003134.step1.auth-only.json` — 4 segments, 71 elements (25 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003134.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003134.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003134.step3.totals.json`
  - **TC-003135** — BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed — TC-003135 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003135.step1.auth-only.json` — 4 segments, 74 elements (30 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003135.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003135.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003135.step3.totals.json`
  - **TC-003136** — BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed — TC-003136 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003136.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003136.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003136.step2.totals.json`
  - **TC-003137** — BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed — TC-003137 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003137.step1.auth-only.json` — 3 segments, 57 elements (20 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-003137.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-003137.step2.completion.json`
  - **TC-003138** — BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed — TC-003138 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003138.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003268** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Magnetic Stripe — TC-003268 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003268.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-003269** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Magnetic Stripe — TC-003269 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003269.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-003269.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003269.step2.totals.json`
  - **TC-003270** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Magnetic Stripe — TC-003270 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003270.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003280** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Mobile Commerce Device — TC-003280 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003280.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-003281** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Mobile Commerce Device — TC-003281 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003281.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-003281.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003281.step2.totals.json`
  - **TC-003282** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Mobile Commerce Device — TC-003282 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003282.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-CREDENTIAL_ON_FILE** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003277** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Credential on File — TC-003277 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003277.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-003278** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Credential on File — TC-003278 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003278.step1.balance-inquiry.json` — 4 segments, 53 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 064` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-003278.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003278.step2.totals.json`
  - **TC-003279** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Credential on File — TC-003279 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003279.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACT** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003257** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contact Chip — TC-003257 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003257.json` — 4 segments, 39 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-003258** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contact Chip — TC-003258 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003258.step1.balance-inquiry.json` — 5 segments, 56 elements (24 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 042` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-003258.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003258.step2.totals.json`
  - **TC-003259** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contact Chip — TC-003259 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003259.json` — 4 segments, 39 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-003260** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contact Chip — TC-003260 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003260.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACTLESS** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003261** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contactless Chip — TC-003261 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003261.json` — 4 segments, 39 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-003262** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contactless Chip — TC-003262 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003262.step1.balance-inquiry.json` — 5 segments, 56 elements (24 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 042` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-003262.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003262.step2.totals.json`
  - **TC-003263** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contactless Chip — TC-003263 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003263.json` — 4 segments, 39 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-003264** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contactless Chip — TC-003264 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003264.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-003368** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contactless Chip — TC-003368 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003368.json` — 4 segments, 31 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 089` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_FALLBACK** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003274** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Chip Fallback — TC-003274 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003274.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-003275** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Chip Fallback — TC-003275 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003275.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-003275.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003275.step2.totals.json`
  - **TC-003276** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Chip Fallback — TC-003276 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003276.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003265** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Magnetic Stripe — TC-003265 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003265.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-003266** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Magnetic Stripe — TC-003266 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003266.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-003266.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003266.step2.totals.json`
  - **TC-003267** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Magnetic Stripe — TC-003267 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003267.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MANUAL** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003271** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Manual / Keyed — TC-003271 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003271.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-003272** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Manual / Keyed — TC-003272 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003272.step1.balance-inquiry.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-003272.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003272.step2.totals.json`
  - **TC-003273** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Manual / Keyed — TC-003273 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003273.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MANUAL@MCC_6051** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MANUAL@MCC_6211** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003204** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Credential on File — TC-003204 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003204.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-003205** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Credential on File — TC-003205 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003205.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-003206** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Credential on File — TC-003206 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003206.step1.moto-auth-only.json` — 3 segments, 75 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-003206.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003206.step2.cancellation.json`
  - **TC-003207** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Credential on File — TC-003207 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003207.step1.moto-auth-only.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-003207.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-003207.step2.completion.json`
  - **TC-003208** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Credential on File — TC-003208 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003208.step1.moto-auth-only.json` — 3 segments, 114 elements (31 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-003208.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003208.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-003208.step3.cancellation.json`
  - **TC-003209** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Credential on File — TC-003209 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003209.step1.moto-auth-only.json` — 4 segments, 89 elements (25 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-003209.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003209.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003209.step3.totals.json`
  - **TC-003210** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Credential on File — TC-003210 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003210.step1.moto-auth-only.json` — 4 segments, 89 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-003210.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-003210.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003210.step3.totals.json`
  - **TC-003211** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Credential on File — TC-003211 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003211.step1.moto-auth-only.json` — 4 segments, 53 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-003211.step1.moto-auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003211.step2.totals.json`
  - **TC-003212** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Credential on File — TC-003212 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003212.step1.moto-auth-only.json` — 3 segments, 72 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-003212.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-003212.step2.completion.json`
  - **TC-003213** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Credential on File — TC-003213 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003213.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-003214** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Credential on File — TC-003214 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003214.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_AUTH_ONLY-MANUAL** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003187** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Manual / Keyed — TC-003187 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003187.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-003188** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Manual / Keyed — TC-003188 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003188.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-003189** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Manual / Keyed — TC-003189 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003189.step1.moto-auth-only.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-003189.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003189.step2.cancellation.json`
  - **TC-003190** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Manual / Keyed — TC-003190 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003190.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-003190.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-003190.step2.completion.json`
  - **TC-003191** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Manual / Keyed — TC-003191 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003191.step1.moto-auth-only.json` — 3 segments, 87 elements (31 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-003191.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003191.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-003191.step3.cancellation.json`
  - **TC-003192** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Manual / Keyed — TC-003192 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003192.step1.moto-auth-only.json` — 4 segments, 71 elements (25 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-003192.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-003192.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003192.step3.totals.json`
  - **TC-003193** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Manual / Keyed — TC-003193 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003193.step1.moto-auth-only.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-003193.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-003193.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003193.step3.totals.json`
  - **TC-003194** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Manual / Keyed — TC-003194 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003194.step1.moto-auth-only.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-003194.step1.moto-auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003194.step2.totals.json`
  - **TC-003195** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Manual / Keyed — TC-003195 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003195.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-003195.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-003195.step2.completion.json`
  - **TC-003196** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Manual / Keyed — TC-003196 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003196.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-003197** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Manual / Keyed — TC-003197 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003197.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-003198** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Manual / Keyed — TC-003198 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003198.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003199** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Manual / Keyed — TC-003199 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003199.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003200** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Manual / Keyed — TC-003200 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003200.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003201** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Manual / Keyed — TC-003201 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003201.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003202** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Manual / Keyed — TC-003202 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003202.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-003203** — BUYPASS ATL105 Discover Network Credit Mail/Phone Authorization Only – Manual / Keyed — TC-003203 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003203.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_PURCHASE-CREDENTIAL_ON_FILE** — BUYPASS ATL105 Discover Network Credit Mail/Phone Purchase – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003043** — BUYPASS ATL105 Discover Network Credit Mail/Phone Purchase – Credential on File — TC-003043 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003043.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-003044** — BUYPASS ATL105 Discover Network Credit Mail/Phone Purchase – Credential on File — TC-003044 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003044.step1.moto-purchase.json` — 3 segments, 75 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-003044.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-003044.step2.moto-reversal.json`
  - **TC-003045** — BUYPASS ATL105 Discover Network Credit Mail/Phone Purchase – Credential on File — TC-003045 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003045.step1.moto-purchase.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-003045.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003045.step2.timeout-reversal.json`
  - **TC-003046** — BUYPASS ATL105 Discover Network Credit Mail/Phone Purchase – Credential on File — TC-003046 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003046.step1.moto-purchase.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-003046.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003046.step2.timeout-reversal.json`
  - **TC-003047** — BUYPASS ATL105 Discover Network Credit Mail/Phone Purchase – Credential on File — TC-003047 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003047.step1.moto-purchase.json` — 3 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-003047.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003047.step2.timeout-reversal.json`
    - Step 3 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-003047.step3.moto-purchase.json`
  - **TC-003048** — BUYPASS ATL105 Discover Network Credit Mail/Phone Purchase – Credential on File — TC-003048 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003048.step1.moto-purchase.json` — 4 segments, 92 elements (30 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-003048.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-003048.step2.moto-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003048.step3.totals.json`
  - **TC-003049** — BUYPASS ATL105 Discover Network Credit Mail/Phone Purchase – Credential on File — TC-003049 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003049.step1.moto-purchase.json` — 4 segments, 89 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-003049.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003049.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003049.step3.totals.json`
  - **TC-003050** — BUYPASS ATL105 Discover Network Credit Mail/Phone Purchase – Credential on File — TC-003050 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003050.step1.moto-purchase.json` — 4 segments, 53 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-003050.step1.moto-purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003050.step2.totals.json`
  - **TC-003051** — BUYPASS ATL105 Discover Network Credit Mail/Phone Purchase – Credential on File — TC-003051 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003051.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-003052** — BUYPASS ATL105 Discover Network Credit Mail/Phone Purchase – Credential on File — TC-003052 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003052.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-MOTO_PURCHASE-MANUAL** — BUYPASS ATL105 Discover Network Credit Mail/Phone Purchase – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003033** — BUYPASS ATL105 Discover Network Credit Mail/Phone Purchase – Manual / Keyed — TC-003033 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003033.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-003034** — BUYPASS ATL105 Discover Network Credit Mail/Phone Purchase – Manual / Keyed — TC-003034 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003034.step1.moto-purchase.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-003034.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-003034.step2.moto-reversal.json`
  - **TC-003035** — BUYPASS ATL105 Discover Network Credit Mail/Phone Purchase – Manual / Keyed — TC-003035 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003035.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-003035.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003035.step2.timeout-reversal.json`
  - **TC-003036** — BUYPASS ATL105 Discover Network Credit Mail/Phone Purchase – Manual / Keyed — TC-003036 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003036.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-003036.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003036.step2.timeout-reversal.json`
  - **TC-003037** — BUYPASS ATL105 Discover Network Credit Mail/Phone Purchase – Manual / Keyed — TC-003037 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003037.step1.moto-purchase.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-003037.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003037.step2.timeout-reversal.json`
    - Step 3 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-003037.step3.moto-purchase.json`
  - **TC-003038** — BUYPASS ATL105 Discover Network Credit Mail/Phone Purchase – Manual / Keyed — TC-003038 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003038.step1.moto-purchase.json` — 4 segments, 74 elements (30 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-003038.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-003038.step2.moto-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003038.step3.totals.json`
  - **TC-003039** — BUYPASS ATL105 Discover Network Credit Mail/Phone Purchase – Manual / Keyed — TC-003039 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003039.step1.moto-purchase.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-003039.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003039.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003039.step3.totals.json`
  - **TC-003040** — BUYPASS ATL105 Discover Network Credit Mail/Phone Purchase – Manual / Keyed — TC-003040 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003040.step1.moto-purchase.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-003040.step1.moto-purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003040.step2.totals.json`
  - **TC-003041** — BUYPASS ATL105 Discover Network Credit Mail/Phone Purchase – Manual / Keyed — TC-003041 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003041.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-003042** — BUYPASS ATL105 Discover Network Credit Mail/Phone Purchase – Manual / Keyed — TC-003042 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003042.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002832** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002832 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002832.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002834** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002834 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002834.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002835** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002835 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002835.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002836** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002836 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002836.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002837** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002837 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002837.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002839** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002839 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002839.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002840** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002840 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002840.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002846** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002846 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002846.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002847** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002847 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002847.json` — 3 segments, 33 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002848** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002848 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002848.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002849** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002849 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002849.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002850** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002850 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002850.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002851** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002851 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002851.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002852** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002852 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002852.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002853** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002853 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002853.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002854** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002854 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002854.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 138` (spec_derived, pNone)
  - **TC-002855** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002855 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002855.step1.purchase.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002855.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002855.step2.reversal.json`
  - **TC-002856** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002856 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002856.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002856.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002856.step2.timeout-reversal.json`
  - **TC-002857** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002857 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002857.step1.purchase.json` — 3 segments, 57 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002857.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-002857.step2.void.json`
  - **TC-002858** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002858 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002858.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002858.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002858.step2.timeout-reversal.json`
  - **TC-002859** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002859 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002859.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002859.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-002859.step2.split-tender.json`
  - **TC-002860** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002860 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002860.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002860.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002860.step2.timeout-reversal.json`
  - **TC-002861** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002861 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002861.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002861.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002861.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002861.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002861.step4.timeout-reversal.json`
  - **TC-002862** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002862 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002862.step1.purchase.json` — 4 segments, 74 elements (30 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002862.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002862.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002862.step3.totals.json`
  - **TC-002863** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002863 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002863.step1.purchase.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002863.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002863.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002863.step3.totals.json`
  - **TC-002864** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002864 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002864.step1.purchase.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002864.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002864.step2.totals.json`
  - **TC-002866** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002866 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002866.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002867** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002867 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002867.json` — 3 segments, 30 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002868** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-002868 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002868.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003301** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-003301 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003301.json` — 4 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-003303** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-003303 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-003303 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-003304** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-003304 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003304.step1.purchase.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003304.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003304.step2.timeout-reversal.json`
  - **TC-003306** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe — TC-003306 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003306.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002992** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-002992 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002992.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002994** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-002994 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002994.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002995** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-002995 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002995.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002996** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-002996 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002996.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002997** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-002997 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002997.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002999** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-002999 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002999.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003000** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003000 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003000.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003006** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003006 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003006.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003007** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003007 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003007.json` — 3 segments, 33 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003008** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003008 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003008.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003009** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003009 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003009.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003010** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003010 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-003010.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003011** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003011 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-003011.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003012** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003012 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-003012 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-003013** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003013 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003013.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003014** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003014 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003014.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003015** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003015 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003015.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003016** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003016 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003016.step1.purchase.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003016.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003016.step2.reversal.json`
  - **TC-003017** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003017 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003017.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003017.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003017.step2.timeout-reversal.json`
  - **TC-003018** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003018 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003018.step1.purchase.json` — 3 segments, 57 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003018.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-003018.step2.void.json`
  - **TC-003019** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003019 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003019.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003019.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003019.step2.timeout-reversal.json`
  - **TC-003020** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003020 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003020.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003020.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-003020.step2.split-tender.json`
  - **TC-003021** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003021 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003021.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003021.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003021.step2.timeout-reversal.json`
  - **TC-003022** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003022 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003022.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003022.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003022.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003022.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003022.step4.timeout-reversal.json`
  - **TC-003023** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003023 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003023.step1.purchase.json` — 4 segments, 74 elements (30 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003023.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-003023.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003023.step3.totals.json`
  - **TC-003024** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003024 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003024.step1.purchase.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003024.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003024.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003024.step3.totals.json`
  - **TC-003025** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003025 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003025.step1.purchase.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003025.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003025.step2.totals.json`
  - **TC-003027** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003027 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003027.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003028** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003028 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003028.json` — 3 segments, 30 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003029** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003029 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003029.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@MCC_5542** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003307** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003307 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003307.json` — 4 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-003309** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003309 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-003309 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-003310** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003310 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003310.step1.purchase.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003310.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003310.step2.timeout-reversal.json`
  - **TC-003312** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-003312 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003312.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-CREDENTIAL_ON_FILE** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002952** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002952 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002952.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002954** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002954 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002954.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002955** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002955 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002955.json` — 3 segments, 39 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002956** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002956 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002956.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002957** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002957 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002957.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002959** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002959 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002959.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002960** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002960 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002960.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002966** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002966 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002966.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002967** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002967 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002967.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002968** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002968 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002968.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002969** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002969 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002969.json` — 3 segments, 38 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002970** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002970 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002970.json` — 3 segments, 38 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002971** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002971 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002971.json` — 3 segments, 39 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002972** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002972 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002972.json` — 3 segments, 39 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002973** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002973 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002973.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002974** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002974 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002974.step1.purchase.json` — 3 segments, 75 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002974.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002974.step2.reversal.json`
  - **TC-002975** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002975 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002975.step1.purchase.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002975.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002975.step2.timeout-reversal.json`
  - **TC-002976** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002976 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002976.step1.purchase.json` — 3 segments, 75 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002976.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-002976.step2.void.json`
  - **TC-002977** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002977 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002977.step1.purchase.json` — 3 segments, 72 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002977.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002977.step2.timeout-reversal.json`
  - **TC-002978** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002978 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002978.step1.purchase.json` — 3 segments, 71 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002978.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-002978.step2.split-tender.json`
  - **TC-002979** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002979 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002979.step1.purchase.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002979.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002979.step2.timeout-reversal.json`
  - **TC-002980** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002980 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002980.step1.purchase.json` — 3 segments, 144 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002980.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002980.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002980.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002980.step4.timeout-reversal.json`
  - **TC-002981** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002981 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002981.step1.purchase.json` — 4 segments, 92 elements (30 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002981.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002981.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002981.step3.totals.json`
  - **TC-002982** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002982 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002982.step1.purchase.json` — 4 segments, 89 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002982.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002982.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002982.step3.totals.json`
  - **TC-002983** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002983 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002983.step1.purchase.json` — 4 segments, 53 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002983.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002983.step2.totals.json`
  - **TC-002985** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002985 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002985.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002986** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002986 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002986.json` — 3 segments, 39 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002987** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002987 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002987.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002989** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Credential on File — TC-002989 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002989.json` — 3 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002695** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002695 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002695.json` — 4 segments, 39 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002697** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002697 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002697.json` — 4 segments, 42 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002698** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002698 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002698.json` — 4 segments, 42 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002699** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002699 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002699.json` — 4 segments, 42 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002700** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002700 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002700.json` — 4 segments, 42 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002702** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002702 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002702.json` — 4 segments, 42 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002703** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002703 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002703.json` — 4 segments, 42 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002709** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002709 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002709.json` — 4 segments, 42 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002710** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002710 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002710.json` — 4 segments, 42 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002711** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002711 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002711.json` — 4 segments, 39 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002712** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002712 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002712.json` — 4 segments, 39 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002713** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002713 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002713.json` — 4 segments, 41 elements (17 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002714** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002714 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002714.json` — 4 segments, 41 elements (17 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002715** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002715 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002715.json` — 4 segments, 42 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002717** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002717 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002717.json` — 4 segments, 42 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002718** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002718 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002718.json` — 4 segments, 42 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002719** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002719 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002719.json` — 4 segments, 39 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002720** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002720 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002720.step1.purchase.json` — 4 segments, 69 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002720.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002720.step2.reversal.json`
  - **TC-002721** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002721 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002721.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002721.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002721.step2.timeout-reversal.json`
  - **TC-002722** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002722 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002722.step1.purchase.json` — 4 segments, 69 elements (26 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002722.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-002722.step2.void.json`
  - **TC-002723** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002723 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002723.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002723.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002723.step2.timeout-reversal.json`
  - **TC-002724** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002724 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002724.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002724.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-002724.step2.split-tender.json`
  - **TC-002725** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002725 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002725.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002725.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002725.step2.timeout-reversal.json`
  - **TC-002726** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002726 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002726.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002726.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002726.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002726.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002726.step4.timeout-reversal.json`
  - **TC-002727** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002727 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002727.step1.purchase.json` — 5 segments, 86 elements (35 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002727.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002727.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002727.step3.totals.json`
  - **TC-002728** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002728 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002728.step1.purchase.json` — 5 segments, 83 elements (33 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002728.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002728.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002728.step3.totals.json`
  - **TC-002729** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002729 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002729.step1.purchase.json` — 5 segments, 56 elements (24 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002729.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002729.step2.totals.json`
  - **TC-002731** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002731 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002731.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002732** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002732 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002732.json` — 4 segments, 42 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002733** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-002733 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002733.json` — 4 segments, 42 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003369** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-003369 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003369.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@MCC_5542** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003362** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-003362 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003362.json` — 5 segments, 51 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003283** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-003283 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003283.json` — 5 segments, 48 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-003285** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-003285 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-003285 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-003286** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-003286 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003286.step1.purchase.json` — 5 segments, 84 elements (23 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003286.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003286.step2.timeout-reversal.json`
  - **TC-003288** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip — TC-003288 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003288.json` — 5 segments, 51 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACT@UTILITIES-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002737** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002737 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002737.json` — 4 segments, 39 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002739** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002739 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002739.json` — 4 segments, 42 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002740** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002740 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002740.json` — 4 segments, 42 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002741** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002741 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002741.json` — 4 segments, 42 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002742** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002742 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002742.json` — 4 segments, 42 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002744** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002744 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002744.json` — 4 segments, 42 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002745** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002745 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002745.json` — 4 segments, 42 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002751** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002751 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002751.json` — 4 segments, 42 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002752** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002752 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002752.json` — 4 segments, 42 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002753** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002753 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002753.json` — 4 segments, 39 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002754** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002754 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002754.json` — 4 segments, 39 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002755** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002755 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002755.json` — 4 segments, 41 elements (17 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002756** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002756 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002756.json` — 4 segments, 41 elements (17 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002758** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002758 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002758.json` — 4 segments, 42 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002759** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002759 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002759.json` — 4 segments, 42 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002760** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002760 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002760.json` — 4 segments, 39 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002761** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002761 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002761.step1.purchase.json` — 4 segments, 69 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002761.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002761.step2.reversal.json`
  - **TC-002762** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002762 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002762.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002762.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002762.step2.timeout-reversal.json`
  - **TC-002763** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002763 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002763.step1.purchase.json` — 4 segments, 69 elements (26 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002763.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-002763.step2.void.json`
  - **TC-002764** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002764 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002764.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002764.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002764.step2.timeout-reversal.json`
  - **TC-002765** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002765 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002765.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002765.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-002765.step2.split-tender.json`
  - **TC-002766** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002766 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002766.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002766.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002766.step2.timeout-reversal.json`
  - **TC-002767** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002767 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002767.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002767.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002767.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002767.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002767.step4.timeout-reversal.json`
  - **TC-002768** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002768 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002768.step1.purchase.json` — 5 segments, 86 elements (35 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002768.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002768.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002768.step3.totals.json`
  - **TC-002769** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002769 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002769.step1.purchase.json` — 5 segments, 83 elements (33 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002769.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002769.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002769.step3.totals.json`
  - **TC-002770** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002770 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002770.step1.purchase.json` — 5 segments, 56 elements (24 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002770.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002770.step2.totals.json`
  - **TC-002772** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002772 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002772.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002773** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002773 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002773.json` — 4 segments, 42 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002774** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-002774 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002774.json` — 4 segments, 42 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003367** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-003367 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003367.json` — 4 segments, 32 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 070` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@MCC_5542** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003363** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-003363 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003363.json` — 5 segments, 51 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003289** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-003289 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003289.json` — 5 segments, 48 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-003291** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-003291 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-003291 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-003292** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-003292 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003292.step1.purchase.json` — 5 segments, 84 elements (23 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003292.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003292.step2.timeout-reversal.json`
  - **TC-003294** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip — TC-003294 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003294.json` — 5 segments, 51 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_CONTACTLESS@UTILITIES-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002912** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002912 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002912.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002914** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002914 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002914.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002915** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002915 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002915.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002916** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002916 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002916.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002917** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002917 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002917.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002919** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002919 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002919.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002920** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002920 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002920.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002926** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002926 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002926.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002927** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002927 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002927.json` — 3 segments, 33 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002928** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002928 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002928.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002929** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002929 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002929.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002930** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002930 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002930.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002931** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002931 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002931.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002932** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002932 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002932.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002933** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002933 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002933.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002934** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002934 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002934.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002935** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002935 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002935.step1.purchase.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002935.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002935.step2.reversal.json`
  - **TC-002936** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002936 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002936.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002936.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002936.step2.timeout-reversal.json`
  - **TC-002937** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002937 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002937.step1.purchase.json` — 3 segments, 57 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002937.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-002937.step2.void.json`
  - **TC-002938** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002938 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002938.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002938.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002938.step2.timeout-reversal.json`
  - **TC-002939** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002939 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002939.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002939.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-002939.step2.split-tender.json`
  - **TC-002940** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002940 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002940.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002940.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002940.step2.timeout-reversal.json`
  - **TC-002941** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002941 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002941.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002941.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002941.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002941.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002941.step4.timeout-reversal.json`
  - **TC-002942** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002942 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002942.step1.purchase.json` — 4 segments, 74 elements (30 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002942.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002942.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002942.step3.totals.json`
  - **TC-002943** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002943 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002943.step1.purchase.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002943.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002943.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002943.step3.totals.json`
  - **TC-002944** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002944 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002944.step1.purchase.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002944.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002944.step2.totals.json`
  - **TC-002946** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002946 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002946.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002947** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002947 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002947.json` — 3 segments, 30 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002948** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback — TC-002948 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002948.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002778** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002778 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002778.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002780** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002780 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002780.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002781** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002781 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002781.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002782** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002782 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002782.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002783** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002783 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002783.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002785** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002785 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002785.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002786** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002786 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002786.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002792** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002792 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002792.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002793** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002793 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002793.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002794** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002794 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002794.json` — 3 segments, 33 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002795** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002795 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002795.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002796** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002796 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002796.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002797** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002797 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002797.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002798** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002798 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002798.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002799** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002799 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002799.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002800** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002800 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002800.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002801** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002801 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002801.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002802** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002802 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002802.json` — 3 segments, 27 elements (9 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002803** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002803 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002803.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 138` (spec_derived, pNone)
  - **TC-002804** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002804 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002804.step1.purchase.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002804.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002804.step2.reversal.json`
  - **TC-002805** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002805 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002805.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002805.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002805.step2.timeout-reversal.json`
  - **TC-002806** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002806 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002806.step1.purchase.json` — 3 segments, 57 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002806.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-002806.step2.void.json`
  - **TC-002807** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002807 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002807.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002807.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002807.step2.timeout-reversal.json`
  - **TC-002808** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002808 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002808.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002808.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-002808.step2.split-tender.json`
  - **TC-002809** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002809 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002809.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002809.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002809.step2.timeout-reversal.json`
  - **TC-002810** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002810 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002810.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002810.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002810.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002810.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002810.step4.timeout-reversal.json`
  - **TC-002811** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002811 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002811.step1.purchase.json` — 4 segments, 74 elements (30 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002811.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002811.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002811.step3.totals.json`
  - **TC-002812** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002812 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002812.step1.purchase.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002812.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002812.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002812.step3.totals.json`
  - **TC-002813** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002813 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002813.step1.purchase.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002813.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002813.step2.totals.json`
  - **TC-002815** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002815 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002815.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002816** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002816 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002816.json` — 3 segments, 30 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002817** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002817 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002817.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002821** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002821 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002821.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-002831** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-002831 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002831.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003295** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-003295 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003295.json` — 4 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-003297** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-003297 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-003297 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-003298** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-003298 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003298.step1.purchase.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-003298.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-003298.step2.timeout-reversal.json`
  - **TC-003300** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe — TC-003300 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003300.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MAGSTRIPE@UTILITIES-UNATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002872** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002872 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002872.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002874** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002874 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002874.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002875** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002875 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002875.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002876** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002876 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002876.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002877** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002877 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002877.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002879** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002879 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002879.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002880** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002880 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002880.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002886** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002886 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002886.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002887** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002887 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002887.json` — 3 segments, 33 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002888** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002888 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002888.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002889** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002889 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002889.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002890** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002890 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002890.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002891** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002891 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002891.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002892** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002892 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002892.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002893** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002893 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002893.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002894** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002894 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002894.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002895** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002895 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002895.step1.purchase.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002895.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002895.step2.reversal.json`
  - **TC-002896** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002896 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002896.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002896.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002896.step2.timeout-reversal.json`
  - **TC-002897** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002897 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002897.step1.purchase.json` — 3 segments, 57 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002897.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-002897.step2.void.json`
  - **TC-002898** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002898 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002898.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002898.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002898.step2.timeout-reversal.json`
  - **TC-002899** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002899 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002899.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002899.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-002899.step2.split-tender.json`
  - **TC-002900** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002900 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002900.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002900.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002900.step2.timeout-reversal.json`
  - **TC-002901** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002901 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002901.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002901.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002901.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002901.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002901.step4.timeout-reversal.json`
  - **TC-002902** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002902 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002902.step1.purchase.json` — 4 segments, 74 elements (30 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002902.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002902.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002902.step3.totals.json`
  - **TC-002903** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002903 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002903.step1.purchase.json` — 4 segments, 71 elements (28 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002903.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002903.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002903.step3.totals.json`
  - **TC-002904** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002904 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002904.step1.purchase.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002904.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002904.step2.totals.json`
  - **TC-002906** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002906 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002906.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002907** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002907 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002907.json` — 3 segments, 30 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002908** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed — TC-002908 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002908.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003232** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Magnetic Stripe — TC-003232 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003232.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003233** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Magnetic Stripe — TC-003233 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003233.step1.return.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003233.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003233.step2.void-return.json`
  - **TC-003234** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Magnetic Stripe — TC-003234 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003234.step1.return.json` — 4 segments, 74 elements (30 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003234.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003234.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003234.step3.totals.json`
  - **TC-003235** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Magnetic Stripe — TC-003235 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003235.step1.return.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003235.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003235.step2.totals.json`
  - **TC-003236** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Magnetic Stripe — TC-003236 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003236.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003252** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Mobile Commerce Device — TC-003252 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003252.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003253** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Mobile Commerce Device — TC-003253 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003253.step1.return.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003253.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003253.step2.void-return.json`
  - **TC-003254** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Mobile Commerce Device — TC-003254 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003254.step1.return.json` — 4 segments, 74 elements (30 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003254.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003254.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003254.step3.totals.json`
  - **TC-003255** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Mobile Commerce Device — TC-003255 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003255.step1.return.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003255.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003255.step2.totals.json`
  - **TC-003256** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Mobile Commerce Device — TC-003256 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003256.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-CREDENTIAL_ON_FILE** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003247** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Credential on File — TC-003247 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003247.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-003248** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Credential on File — TC-003248 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003248.step1.return.json` — 3 segments, 75 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003248.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003248.step2.void-return.json`
  - **TC-003249** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Credential on File — TC-003249 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003249.step1.return.json` — 4 segments, 92 elements (30 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003249.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003249.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003249.step3.totals.json`
  - **TC-003250** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Credential on File — TC-003250 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003250.step1.return.json` — 4 segments, 53 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003250.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003250.step2.totals.json`
  - **TC-003251** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Credential on File — TC-003251 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003251.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACT** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003215** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contact Chip — TC-003215 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003215.json` — 4 segments, 39 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003216** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contact Chip — TC-003216 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003216.step1.return.json` — 4 segments, 69 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003216.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003216.step2.void-return.json`
  - **TC-003217** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contact Chip — TC-003217 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003217.step1.return.json` — 5 segments, 86 elements (35 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003217.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003217.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003217.step3.totals.json`
  - **TC-003218** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contact Chip — TC-003218 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003218.step1.return.json` — 5 segments, 56 elements (24 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003218.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003218.step2.totals.json`
  - **TC-003219** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contact Chip — TC-003219 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003219.json` — 4 segments, 39 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003220** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contact Chip — TC-003220 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003220.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003371** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contact Chip — TC-003371 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003371.json` — 4 segments, 33 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.LocalDateandLocalTime = 00000000000` (deliberate_violation, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003221** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contactless Chip — TC-003221 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003221.json` — 4 segments, 39 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003222** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contactless Chip — TC-003222 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003222.step1.return.json` — 4 segments, 69 elements (25 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003222.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003222.step2.void-return.json`
  - **TC-003223** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contactless Chip — TC-003223 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003223.step1.return.json` — 5 segments, 86 elements (35 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003223.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003223.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003223.step3.totals.json`
  - **TC-003224** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contactless Chip — TC-003224 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003224.step1.return.json` — 5 segments, 56 elements (24 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003224.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003224.step2.totals.json`
  - **TC-003225** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contactless Chip — TC-003225 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003225.json` — 4 segments, 39 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003226** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contactless Chip — TC-003226 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003226.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003365** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contactless Chip — TC-003365 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003365.json` — 4 segments, 32 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.AccountNumber = AAAAAAAAAAAAAAAAAAAAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_FALLBACK** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003242** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Chip Fallback — TC-003242 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003242.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-003243** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Chip Fallback — TC-003243 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003243.step1.return.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003243.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003243.step2.void-return.json`
  - **TC-003244** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Chip Fallback — TC-003244 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003244.step1.return.json` — 4 segments, 74 elements (30 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003244.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003244.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003244.step3.totals.json`
  - **TC-003245** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Chip Fallback — TC-003245 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003245.step1.return.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003245.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003245.step2.totals.json`
  - **TC-003246** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Chip Fallback — TC-003246 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003246.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MAGSTRIPE** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003227** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Magnetic Stripe — TC-003227 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003227.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-003228** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Magnetic Stripe — TC-003228 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003228.step1.return.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003228.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003228.step2.void-return.json`
  - **TC-003229** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Magnetic Stripe — TC-003229 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003229.step1.return.json` — 4 segments, 74 elements (30 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003229.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003229.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003229.step3.totals.json`
  - **TC-003230** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Magnetic Stripe — TC-003230 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003230.step1.return.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003230.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003230.step2.totals.json`
  - **TC-003231** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Magnetic Stripe — TC-003231 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003231.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MANUAL** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-003237** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Manual / Keyed — TC-003237 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003237.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-003238** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Manual / Keyed — TC-003238 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003238.step1.return.json` — 3 segments, 57 elements (20 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003238.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003238.step2.void-return.json`
  - **TC-003239** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Manual / Keyed — TC-003239 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003239.step1.return.json` — 4 segments, 74 elements (30 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003239.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-003239.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-003239.step3.totals.json`
  - **TC-003240** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Manual / Keyed — TC-003240 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003240.step1.return.json` — 4 segments, 44 elements (19 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-003240.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-003240.step2.totals.json`
  - **TC-003241** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Manual / Keyed — TC-003241 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003241.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-003366** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Manual / Keyed — TC-003366 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-003366.json` — 3 segments, 19 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 076` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-DISCOVER_NETWORK-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Discover Network Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-003012`
- `TC-003285`
- `TC-003291`
- `TC-003297`
- `TC-003303`
- `TC-003309`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
