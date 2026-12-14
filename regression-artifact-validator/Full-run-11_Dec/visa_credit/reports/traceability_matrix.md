# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-d032d40cfc` · Filter `full-atl105` · Selection `{"network": ["VISA"], "platform": ["BUYPASS"], "program": ["CREDIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T11:51:15.295352+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T11:51:23.350990+00:00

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
| Total scenarios / test cases | 238 / 666 |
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
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001131 |  | PASS | test_data/TD-TC-001131.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001132 |  | PASS | test_data/TD-TC-001132.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001133 |  | PASS | test_data/TD-TC-001133.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001134 |  | PASS | step 1: test_data/TD-TC-001134.step1.auth-only.json; step 2: test_data/TD-TC-001134.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001135 |  | PASS | step 1: test_data/TD-TC-001135.step1.auth-only.json; step 2: test_data/TD-TC-001135.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001136 |  | PASS | step 1: test_data/TD-TC-001136.step1.auth-only.json; step 2: test_data/TD-TC-001136.step2.completion.json; step 3: test_data/TD-TC-001136.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001137 |  | PASS | step 1: test_data/TD-TC-001137.step1.auth-only.json; step 2: test_data/TD-TC-001137.step2.completion.json; step 3: test_data/TD-TC-001137.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001138 |  | PASS | step 1: test_data/TD-TC-001138.step1.auth-only.json; step 2: test_data/TD-TC-001138.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001139 |  | PASS | step 1: test_data/TD-TC-001139.step1.auth-only.json; step 2: test_data/TD-TC-001139.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001140 |  | PASS | step 1: test_data/TD-TC-001140.step1.auth-only.json; step 2: test_data/TD-TC-001140.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001141 |  | PASS | step 1: test_data/TD-TC-001141.step1.auth-only.json; step 2: test_data/TD-TC-001141.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001142 |  | PASS | step 1: test_data/TD-TC-001142.step1.auth-only.json; step 2: test_data/TD-TC-001142.step2.auth-only.json; step 3: test_data/TD-TC-001142.step3.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001143 |  | PASS | step 1: test_data/TD-TC-001143.step1.auth-only.json; step 2: test_data/TD-TC-001143.step2.cancellation.json; step 3: test_data/TD-TC-001143.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001144 |  | PASS | step 1: test_data/TD-TC-001144.step1.auth-only.json; step 2: test_data/TD-TC-001144.step2.cancellation.json; step 3: test_data/TD-TC-001144.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001145 |  | PASS | step 1: test_data/TD-TC-001145.step1.auth-only.json; step 2: test_data/TD-TC-001145.step2.completion.json; step 3: test_data/TD-TC-001145.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001146 |  | PASS | step 1: test_data/TD-TC-001146.step1.auth-only.json; step 2: test_data/TD-TC-001146.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001147 |  | PASS | step 1: test_data/TD-TC-001147.step1.auth-only.json; step 2: test_data/TD-TC-001147.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001148 |  | PASS | test_data/TD-TC-001148.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001386 |  | PASS | test_data/TD-TC-001386.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001387 |  | PASS | step 1: test_data/TD-TC-001387.step1.auth-only.json; step 2: test_data/TD-TC-001387.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001388 |  | PASS | step 1: test_data/TD-TC-001388.step1.auth-only.json; step 2: test_data/TD-TC-001388.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001389 |  | PASS | step 1: test_data/TD-TC-001389.step1.auth-only.json; step 2: test_data/TD-TC-001389.step2.completion.json; step 3: test_data/TD-TC-001389.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001390 |  | PASS | step 1: test_data/TD-TC-001390.step1.auth-only.json; step 2: test_data/TD-TC-001390.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001391 |  | PASS | step 1: test_data/TD-TC-001391.step1.auth-only.json; step 2: test_data/TD-TC-001391.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001392 |  | PASS | step 1: test_data/TD-TC-001392.step1.auth-only.json; step 2: test_data/TD-TC-001392.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001393 |  | PASS | step 1: test_data/TD-TC-001393.step1.auth-only.json; step 2: test_data/TD-TC-001393.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001394 |  | PASS | step 1: test_data/TD-TC-001394.step1.auth-only.json; step 2: test_data/TD-TC-001394.step2.auth-only.json; step 3: test_data/TD-TC-001394.step3.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001395 |  | PASS | step 1: test_data/TD-TC-001395.step1.auth-only.json; step 2: test_data/TD-TC-001395.step2.cancellation.json; step 3: test_data/TD-TC-001395.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001203 |  | PASS | test_data/TD-TC-001203.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001204 |  | PASS | test_data/TD-TC-001204.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001205 |  | PASS | test_data/TD-TC-001205.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001206 |  | PASS | step 1: test_data/TD-TC-001206.step1.auth-only.json; step 2: test_data/TD-TC-001206.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001207 |  | PASS | step 1: test_data/TD-TC-001207.step1.auth-only.json; step 2: test_data/TD-TC-001207.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001208 |  | PASS | step 1: test_data/TD-TC-001208.step1.auth-only.json; step 2: test_data/TD-TC-001208.step2.completion.json; step 3: test_data/TD-TC-001208.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001209 |  | PASS | step 1: test_data/TD-TC-001209.step1.auth-only.json; step 2: test_data/TD-TC-001209.step2.completion.json; step 3: test_data/TD-TC-001209.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001210 |  | PASS | step 1: test_data/TD-TC-001210.step1.auth-only.json; step 2: test_data/TD-TC-001210.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001211 |  | PASS | step 1: test_data/TD-TC-001211.step1.auth-only.json; step 2: test_data/TD-TC-001211.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001212 |  | PASS | step 1: test_data/TD-TC-001212.step1.auth-only.json; step 2: test_data/TD-TC-001212.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001213 |  | PASS | step 1: test_data/TD-TC-001213.step1.auth-only.json; step 2: test_data/TD-TC-001213.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001214 |  | PASS | step 1: test_data/TD-TC-001214.step1.auth-only.json; step 2: test_data/TD-TC-001214.step2.auth-only.json; step 3: test_data/TD-TC-001214.step3.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001215 |  | PASS | step 1: test_data/TD-TC-001215.step1.auth-only.json; step 2: test_data/TD-TC-001215.step2.cancellation.json; step 3: test_data/TD-TC-001215.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001216 |  | PASS | step 1: test_data/TD-TC-001216.step1.auth-only.json; step 2: test_data/TD-TC-001216.step2.cancellation.json; step 3: test_data/TD-TC-001216.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001217 |  | PASS | step 1: test_data/TD-TC-001217.step1.auth-only.json; step 2: test_data/TD-TC-001217.step2.completion.json; step 3: test_data/TD-TC-001217.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001218 |  | PASS | step 1: test_data/TD-TC-001218.step1.auth-only.json; step 2: test_data/TD-TC-001218.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001219 |  | PASS | step 1: test_data/TD-TC-001219.step1.auth-only.json; step 2: test_data/TD-TC-001219.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-001220 |  | PASS | test_data/TD-TC-001220.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001396 |  | PASS | test_data/TD-TC-001396.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001397 |  | PASS | step 1: test_data/TD-TC-001397.step1.auth-only.json; step 2: test_data/TD-TC-001397.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001398 |  | PASS | step 1: test_data/TD-TC-001398.step1.auth-only.json; step 2: test_data/TD-TC-001398.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001399 |  | PASS | step 1: test_data/TD-TC-001399.step1.auth-only.json; step 2: test_data/TD-TC-001399.step2.completion.json; step 3: test_data/TD-TC-001399.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001400 |  | PASS | step 1: test_data/TD-TC-001400.step1.auth-only.json; step 2: test_data/TD-TC-001400.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001401 |  | PASS | step 1: test_data/TD-TC-001401.step1.auth-only.json; step 2: test_data/TD-TC-001401.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001402 |  | PASS | step 1: test_data/TD-TC-001402.step1.auth-only.json; step 2: test_data/TD-TC-001402.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001403 |  | PASS | step 1: test_data/TD-TC-001403.step1.auth-only.json; step 2: test_data/TD-TC-001403.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001404 |  | PASS | step 1: test_data/TD-TC-001404.step1.auth-only.json; step 2: test_data/TD-TC-001404.step2.auth-only.json; step 3: test_data/TD-TC-001404.step3.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001405 |  | PASS | step 1: test_data/TD-TC-001405.step1.auth-only.json; step 2: test_data/TD-TC-001405.step2.cancellation.json; step 3: test_data/TD-TC-001405.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001185 |  | PASS | test_data/TD-TC-001185.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001186 |  | PASS | test_data/TD-TC-001186.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001187 |  | PASS | test_data/TD-TC-001187.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001188 |  | PASS | step 1: test_data/TD-TC-001188.step1.auth-only.json; step 2: test_data/TD-TC-001188.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001189 |  | PASS | step 1: test_data/TD-TC-001189.step1.auth-only.json; step 2: test_data/TD-TC-001189.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001190 |  | PASS | step 1: test_data/TD-TC-001190.step1.auth-only.json; step 2: test_data/TD-TC-001190.step2.completion.json; step 3: test_data/TD-TC-001190.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001191 |  | PASS | step 1: test_data/TD-TC-001191.step1.auth-only.json; step 2: test_data/TD-TC-001191.step2.completion.json; step 3: test_data/TD-TC-001191.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001192 |  | PASS | step 1: test_data/TD-TC-001192.step1.auth-only.json; step 2: test_data/TD-TC-001192.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001193 |  | PASS | step 1: test_data/TD-TC-001193.step1.auth-only.json; step 2: test_data/TD-TC-001193.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001194 |  | PASS | step 1: test_data/TD-TC-001194.step1.auth-only.json; step 2: test_data/TD-TC-001194.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001195 |  | PASS | step 1: test_data/TD-TC-001195.step1.auth-only.json; step 2: test_data/TD-TC-001195.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001196 |  | PASS | step 1: test_data/TD-TC-001196.step1.auth-only.json; step 2: test_data/TD-TC-001196.step2.auth-only.json; step 3: test_data/TD-TC-001196.step3.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001197 |  | PASS | step 1: test_data/TD-TC-001197.step1.auth-only.json; step 2: test_data/TD-TC-001197.step2.cancellation.json; step 3: test_data/TD-TC-001197.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001198 |  | PASS | step 1: test_data/TD-TC-001198.step1.auth-only.json; step 2: test_data/TD-TC-001198.step2.cancellation.json; step 3: test_data/TD-TC-001198.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001199 |  | PASS | step 1: test_data/TD-TC-001199.step1.auth-only.json; step 2: test_data/TD-TC-001199.step2.completion.json; step 3: test_data/TD-TC-001199.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001200 |  | PASS | step 1: test_data/TD-TC-001200.step1.auth-only.json; step 2: test_data/TD-TC-001200.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001201 |  | PASS | step 1: test_data/TD-TC-001201.step1.auth-only.json; step 2: test_data/TD-TC-001201.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001202 |  | PASS | test_data/TD-TC-001202.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001071 |  | PASS | test_data/TD-TC-001071.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001072 |  | PASS | test_data/TD-TC-001072.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001073 |  | PASS | test_data/TD-TC-001073.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001074 |  | PASS | step 1: test_data/TD-TC-001074.step1.auth-only.json; step 2: test_data/TD-TC-001074.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001075 |  | PASS | step 1: test_data/TD-TC-001075.step1.auth-only.json; step 2: test_data/TD-TC-001075.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001076 |  | PASS | step 1: test_data/TD-TC-001076.step1.auth-only.json; step 2: test_data/TD-TC-001076.step2.completion.json; step 3: test_data/TD-TC-001076.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001077 |  | PASS | step 1: test_data/TD-TC-001077.step1.auth-only.json; step 2: test_data/TD-TC-001077.step2.completion.json; step 3: test_data/TD-TC-001077.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001078 |  | PASS | step 1: test_data/TD-TC-001078.step1.auth-only.json; step 2: test_data/TD-TC-001078.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001079 |  | PASS | step 1: test_data/TD-TC-001079.step1.auth-only.json; step 2: test_data/TD-TC-001079.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001080 |  | PASS | step 1: test_data/TD-TC-001080.step1.auth-only.json; step 2: test_data/TD-TC-001080.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001081 |  | PASS | step 1: test_data/TD-TC-001081.step1.auth-only.json; step 2: test_data/TD-TC-001081.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001082 |  | PASS | step 1: test_data/TD-TC-001082.step1.auth-only.json; step 2: test_data/TD-TC-001082.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001083 |  | PASS | step 1: test_data/TD-TC-001083.step1.auth-only.json; step 2: test_data/TD-TC-001083.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001084 |  | PASS | step 1: test_data/TD-TC-001084.step1.auth-only.json; step 2: test_data/TD-TC-001084.step2.auth-only.json; step 3: test_data/TD-TC-001084.step3.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001085 |  | PASS | step 1: test_data/TD-TC-001085.step1.auth-only.json; step 2: test_data/TD-TC-001085.step2.cancellation.json; step 3: test_data/TD-TC-001085.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001086 |  | PASS | step 1: test_data/TD-TC-001086.step1.auth-only.json; step 2: test_data/TD-TC-001086.step2.cancellation.json; step 3: test_data/TD-TC-001086.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001087 |  | PASS | step 1: test_data/TD-TC-001087.step1.auth-only.json; step 2: test_data/TD-TC-001087.step2.completion.json; step 3: test_data/TD-TC-001087.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001088 |  | PASS | step 1: test_data/TD-TC-001088.step1.auth-only.json; step 2: test_data/TD-TC-001088.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001089 |  | PASS | test_data/TD-TC-001089.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001090 |  | PASS | step 1: test_data/TD-TC-001090.step1.auth-only.json; step 2: test_data/TD-TC-001090.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-001091 |  | PASS | test_data/TD-TC-001091.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-001352 |  | PASS | test_data/TD-TC-001352.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-001353 |  | PASS | step 1: test_data/TD-TC-001353.step1.auth-only.json; step 2: test_data/TD-TC-001353.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-001354 |  | PASS | step 1: test_data/TD-TC-001354.step1.auth-only.json; step 2: test_data/TD-TC-001354.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-001355 |  | PASS | step 1: test_data/TD-TC-001355.step1.auth-only.json; step 2: test_data/TD-TC-001355.step2.completion.json; step 3: test_data/TD-TC-001355.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-001356 |  | PASS | step 1: test_data/TD-TC-001356.step1.auth-only.json; step 2: test_data/TD-TC-001356.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-001357 |  | PASS | step 1: test_data/TD-TC-001357.step1.auth-only.json; step 2: test_data/TD-TC-001357.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-001358 |  | PASS | step 1: test_data/TD-TC-001358.step1.auth-only.json; step 2: test_data/TD-TC-001358.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-001359 |  | PASS | step 1: test_data/TD-TC-001359.step1.auth-only.json; step 2: test_data/TD-TC-001359.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-001360 |  | PASS | step 1: test_data/TD-TC-001360.step1.auth-only.json; step 2: test_data/TD-TC-001360.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-001361 |  | PASS | step 1: test_data/TD-TC-001361.step1.auth-only.json; step 2: test_data/TD-TC-001361.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-001362 |  | PASS | step 1: test_data/TD-TC-001362.step1.auth-only.json; step 2: test_data/TD-TC-001362.step2.auth-only.json; step 3: test_data/TD-TC-001362.step3.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-001363 |  | PASS | step 1: test_data/TD-TC-001363.step1.auth-only.json; step 2: test_data/TD-TC-001363.step2.cancellation.json; step 3: test_data/TD-TC-001363.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001092 |  | PASS | test_data/TD-TC-001092.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001093 |  | PASS | test_data/TD-TC-001093.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001094 |  | PASS | test_data/TD-TC-001094.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001095 |  | PASS | step 1: test_data/TD-TC-001095.step1.auth-only.json; step 2: test_data/TD-TC-001095.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001096 |  | PASS | step 1: test_data/TD-TC-001096.step1.auth-only.json; step 2: test_data/TD-TC-001096.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001097 |  | PASS | step 1: test_data/TD-TC-001097.step1.auth-only.json; step 2: test_data/TD-TC-001097.step2.completion.json; step 3: test_data/TD-TC-001097.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001098 |  | PASS | step 1: test_data/TD-TC-001098.step1.auth-only.json; step 2: test_data/TD-TC-001098.step2.completion.json; step 3: test_data/TD-TC-001098.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001099 |  | PASS | step 1: test_data/TD-TC-001099.step1.auth-only.json; step 2: test_data/TD-TC-001099.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001100 |  | PASS | step 1: test_data/TD-TC-001100.step1.auth-only.json; step 2: test_data/TD-TC-001100.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001101 |  | PASS | step 1: test_data/TD-TC-001101.step1.auth-only.json; step 2: test_data/TD-TC-001101.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001102 |  | PASS | step 1: test_data/TD-TC-001102.step1.auth-only.json; step 2: test_data/TD-TC-001102.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001103 |  | PASS | step 1: test_data/TD-TC-001103.step1.auth-only.json; step 2: test_data/TD-TC-001103.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001104 |  | PASS | step 1: test_data/TD-TC-001104.step1.auth-only.json; step 2: test_data/TD-TC-001104.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001105 |  | PASS | step 1: test_data/TD-TC-001105.step1.auth-only.json; step 2: test_data/TD-TC-001105.step2.auth-only.json; step 3: test_data/TD-TC-001105.step3.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001106 |  | PASS | step 1: test_data/TD-TC-001106.step1.auth-only.json; step 2: test_data/TD-TC-001106.step2.cancellation.json; step 3: test_data/TD-TC-001106.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001107 |  | PASS | step 1: test_data/TD-TC-001107.step1.auth-only.json; step 2: test_data/TD-TC-001107.step2.cancellation.json; step 3: test_data/TD-TC-001107.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001108 |  | PASS | step 1: test_data/TD-TC-001108.step1.auth-only.json; step 2: test_data/TD-TC-001108.step2.completion.json; step 3: test_data/TD-TC-001108.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001109 |  | PASS | step 1: test_data/TD-TC-001109.step1.auth-only.json; step 2: test_data/TD-TC-001109.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001110 |  | PASS | test_data/TD-TC-001110.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001111 |  | PASS | step 1: test_data/TD-TC-001111.step1.auth-only.json; step 2: test_data/TD-TC-001111.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-001112 |  | PASS | test_data/TD-TC-001112.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-001364 |  | PASS | test_data/TD-TC-001364.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-001365 |  | PASS | step 1: test_data/TD-TC-001365.step1.auth-only.json; step 2: test_data/TD-TC-001365.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-001366 |  | PASS | step 1: test_data/TD-TC-001366.step1.auth-only.json; step 2: test_data/TD-TC-001366.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-001367 |  | PASS | step 1: test_data/TD-TC-001367.step1.auth-only.json; step 2: test_data/TD-TC-001367.step2.completion.json; step 3: test_data/TD-TC-001367.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-001368 |  | PASS | step 1: test_data/TD-TC-001368.step1.auth-only.json; step 2: test_data/TD-TC-001368.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-001369 |  | PASS | step 1: test_data/TD-TC-001369.step1.auth-only.json; step 2: test_data/TD-TC-001369.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-001370 |  | PASS | step 1: test_data/TD-TC-001370.step1.auth-only.json; step 2: test_data/TD-TC-001370.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-001371 |  | PASS | step 1: test_data/TD-TC-001371.step1.auth-only.json; step 2: test_data/TD-TC-001371.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-001372 |  | PASS | step 1: test_data/TD-TC-001372.step1.auth-only.json; step 2: test_data/TD-TC-001372.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-001373 |  | PASS | step 1: test_data/TD-TC-001373.step1.auth-only.json; step 2: test_data/TD-TC-001373.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-001374 |  | PASS | step 1: test_data/TD-TC-001374.step1.auth-only.json; step 2: test_data/TD-TC-001374.step2.auth-only.json; step 3: test_data/TD-TC-001374.step3.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-001375 |  | PASS | step 1: test_data/TD-TC-001375.step1.auth-only.json; step 2: test_data/TD-TC-001375.step2.cancellation.json; step 3: test_data/TD-TC-001375.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001167 |  | PASS | test_data/TD-TC-001167.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001168 |  | PASS | test_data/TD-TC-001168.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001169 |  | PASS | test_data/TD-TC-001169.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001170 |  | PASS | step 1: test_data/TD-TC-001170.step1.auth-only.json; step 2: test_data/TD-TC-001170.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001171 |  | PASS | step 1: test_data/TD-TC-001171.step1.auth-only.json; step 2: test_data/TD-TC-001171.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001172 |  | PASS | step 1: test_data/TD-TC-001172.step1.auth-only.json; step 2: test_data/TD-TC-001172.step2.completion.json; step 3: test_data/TD-TC-001172.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001173 |  | PASS | step 1: test_data/TD-TC-001173.step1.auth-only.json; step 2: test_data/TD-TC-001173.step2.completion.json; step 3: test_data/TD-TC-001173.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001174 |  | PASS | step 1: test_data/TD-TC-001174.step1.auth-only.json; step 2: test_data/TD-TC-001174.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001175 |  | PASS | step 1: test_data/TD-TC-001175.step1.auth-only.json; step 2: test_data/TD-TC-001175.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001176 |  | PASS | step 1: test_data/TD-TC-001176.step1.auth-only.json; step 2: test_data/TD-TC-001176.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001177 |  | PASS | step 1: test_data/TD-TC-001177.step1.auth-only.json; step 2: test_data/TD-TC-001177.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001178 |  | PASS | step 1: test_data/TD-TC-001178.step1.auth-only.json; step 2: test_data/TD-TC-001178.step2.auth-only.json; step 3: test_data/TD-TC-001178.step3.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001179 |  | PASS | step 1: test_data/TD-TC-001179.step1.auth-only.json; step 2: test_data/TD-TC-001179.step2.cancellation.json; step 3: test_data/TD-TC-001179.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001180 |  | PASS | step 1: test_data/TD-TC-001180.step1.auth-only.json; step 2: test_data/TD-TC-001180.step2.cancellation.json; step 3: test_data/TD-TC-001180.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001181 |  | PASS | step 1: test_data/TD-TC-001181.step1.auth-only.json; step 2: test_data/TD-TC-001181.step2.completion.json; step 3: test_data/TD-TC-001181.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001182 |  | PASS | step 1: test_data/TD-TC-001182.step1.auth-only.json; step 2: test_data/TD-TC-001182.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001183 |  | PASS | step 1: test_data/TD-TC-001183.step1.auth-only.json; step 2: test_data/TD-TC-001183.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-001184 |  | PASS | test_data/TD-TC-001184.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001113 |  | PASS | test_data/TD-TC-001113.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001114 |  | PASS | test_data/TD-TC-001114.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001115 |  | PASS | test_data/TD-TC-001115.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001116 |  | PASS | step 1: test_data/TD-TC-001116.step1.auth-only.json; step 2: test_data/TD-TC-001116.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001117 |  | PASS | step 1: test_data/TD-TC-001117.step1.auth-only.json; step 2: test_data/TD-TC-001117.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001118 |  | PASS | step 1: test_data/TD-TC-001118.step1.auth-only.json; step 2: test_data/TD-TC-001118.step2.completion.json; step 3: test_data/TD-TC-001118.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001119 |  | PASS | step 1: test_data/TD-TC-001119.step1.auth-only.json; step 2: test_data/TD-TC-001119.step2.completion.json; step 3: test_data/TD-TC-001119.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001120 |  | PASS | step 1: test_data/TD-TC-001120.step1.auth-only.json; step 2: test_data/TD-TC-001120.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001121 |  | PASS | step 1: test_data/TD-TC-001121.step1.auth-only.json; step 2: test_data/TD-TC-001121.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001122 |  | PASS | step 1: test_data/TD-TC-001122.step1.auth-only.json; step 2: test_data/TD-TC-001122.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001123 |  | PASS | step 1: test_data/TD-TC-001123.step1.auth-only.json; step 2: test_data/TD-TC-001123.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001124 |  | PASS | step 1: test_data/TD-TC-001124.step1.auth-only.json; step 2: test_data/TD-TC-001124.step2.auth-only.json; step 3: test_data/TD-TC-001124.step3.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001125 |  | PASS | step 1: test_data/TD-TC-001125.step1.auth-only.json; step 2: test_data/TD-TC-001125.step2.cancellation.json; step 3: test_data/TD-TC-001125.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001126 |  | PASS | step 1: test_data/TD-TC-001126.step1.auth-only.json; step 2: test_data/TD-TC-001126.step2.cancellation.json; step 3: test_data/TD-TC-001126.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001127 |  | PASS | step 1: test_data/TD-TC-001127.step1.auth-only.json; step 2: test_data/TD-TC-001127.step2.completion.json; step 3: test_data/TD-TC-001127.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001128 |  | PASS | step 1: test_data/TD-TC-001128.step1.auth-only.json; step 2: test_data/TD-TC-001128.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001129 |  | PASS | step 1: test_data/TD-TC-001129.step1.auth-only.json; step 2: test_data/TD-TC-001129.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-001130 |  | PASS | test_data/TD-TC-001130.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001376 |  | PASS | test_data/TD-TC-001376.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001377 |  | PASS | step 1: test_data/TD-TC-001377.step1.auth-only.json; step 2: test_data/TD-TC-001377.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001378 |  | PASS | step 1: test_data/TD-TC-001378.step1.auth-only.json; step 2: test_data/TD-TC-001378.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001379 |  | PASS | step 1: test_data/TD-TC-001379.step1.auth-only.json; step 2: test_data/TD-TC-001379.step2.completion.json; step 3: test_data/TD-TC-001379.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001380 |  | PASS | step 1: test_data/TD-TC-001380.step1.auth-only.json; step 2: test_data/TD-TC-001380.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001381 |  | PASS | step 1: test_data/TD-TC-001381.step1.auth-only.json; step 2: test_data/TD-TC-001381.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001382 |  | PASS | step 1: test_data/TD-TC-001382.step1.auth-only.json; step 2: test_data/TD-TC-001382.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001383 |  | PASS | step 1: test_data/TD-TC-001383.step1.auth-only.json; step 2: test_data/TD-TC-001383.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001384 |  | PASS | step 1: test_data/TD-TC-001384.step1.auth-only.json; step 2: test_data/TD-TC-001384.step2.auth-only.json; step 3: test_data/TD-TC-001384.step3.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001385 |  | PASS | step 1: test_data/TD-TC-001385.step1.auth-only.json; step 2: test_data/TD-TC-001385.step2.cancellation.json; step 3: test_data/TD-TC-001385.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL | business_scenario | request | TC-001149 |  | PASS | test_data/TD-TC-001149.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL | business_scenario | request | TC-001150 |  | PASS | test_data/TD-TC-001150.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL | business_scenario | request | TC-001151 |  | PASS | test_data/TD-TC-001151.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL | business_scenario | request | TC-001152 |  | PASS | step 1: test_data/TD-TC-001152.step1.auth-only.json; step 2: test_data/TD-TC-001152.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL | business_scenario | request | TC-001153 |  | PASS | step 1: test_data/TD-TC-001153.step1.auth-only.json; step 2: test_data/TD-TC-001153.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL | business_scenario | request | TC-001154 |  | PASS | step 1: test_data/TD-TC-001154.step1.auth-only.json; step 2: test_data/TD-TC-001154.step2.completion.json; step 3: test_data/TD-TC-001154.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL | business_scenario | request | TC-001155 |  | PASS | step 1: test_data/TD-TC-001155.step1.auth-only.json; step 2: test_data/TD-TC-001155.step2.completion.json; step 3: test_data/TD-TC-001155.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL | business_scenario | request | TC-001156 |  | PASS | step 1: test_data/TD-TC-001156.step1.auth-only.json; step 2: test_data/TD-TC-001156.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL | business_scenario | request | TC-001157 |  | PASS | step 1: test_data/TD-TC-001157.step1.auth-only.json; step 2: test_data/TD-TC-001157.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL | business_scenario | request | TC-001158 |  | PASS | step 1: test_data/TD-TC-001158.step1.auth-only.json; step 2: test_data/TD-TC-001158.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL | business_scenario | request | TC-001159 |  | PASS | step 1: test_data/TD-TC-001159.step1.auth-only.json; step 2: test_data/TD-TC-001159.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL | business_scenario | request | TC-001160 |  | PASS | step 1: test_data/TD-TC-001160.step1.auth-only.json; step 2: test_data/TD-TC-001160.step2.auth-only.json; step 3: test_data/TD-TC-001160.step3.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL | business_scenario | request | TC-001161 |  | PASS | step 1: test_data/TD-TC-001161.step1.auth-only.json; step 2: test_data/TD-TC-001161.step2.cancellation.json; step 3: test_data/TD-TC-001161.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL | business_scenario | request | TC-001162 |  | PASS | step 1: test_data/TD-TC-001162.step1.auth-only.json; step 2: test_data/TD-TC-001162.step2.cancellation.json; step 3: test_data/TD-TC-001162.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL | business_scenario | request | TC-001163 |  | PASS | step 1: test_data/TD-TC-001163.step1.auth-only.json; step 2: test_data/TD-TC-001163.step2.completion.json; step 3: test_data/TD-TC-001163.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL | business_scenario | request | TC-001164 |  | PASS | step 1: test_data/TD-TC-001164.step1.auth-only.json; step 2: test_data/TD-TC-001164.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL | business_scenario | request | TC-001165 |  | PASS | step 1: test_data/TD-TC-001165.step1.auth-only.json; step 2: test_data/TD-TC-001165.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL | business_scenario | request | TC-001166 |  | PASS | test_data/TD-TC-001166.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001302 |  | PASS | test_data/TD-TC-001302.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001303 |  | PASS | step 1: test_data/TD-TC-001303.step1.balance-inquiry.json; step 2: test_data/TD-TC-001303.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001304 |  | PASS | test_data/TD-TC-001304.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001408 |  | PASS | test_data/TD-TC-001408.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-001314 |  | PASS | test_data/TD-TC-001314.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-001315 |  | PASS | step 1: test_data/TD-TC-001315.step1.balance-inquiry.json; step 2: test_data/TD-TC-001315.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-001316 |  | PASS | test_data/TD-TC-001316.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001311 |  | PASS | test_data/TD-TC-001311.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001312 |  | PASS | step 1: test_data/TD-TC-001312.step1.balance-inquiry.json; step 2: test_data/TD-TC-001312.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001313 |  | PASS | test_data/TD-TC-001313.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-001291 |  | PASS | test_data/TD-TC-001291.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-001292 |  | PASS | step 1: test_data/TD-TC-001292.step1.balance-inquiry.json; step 2: test_data/TD-TC-001292.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-001293 |  | PASS | test_data/TD-TC-001293.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACT | business_scenario | request | TC-001294 |  | PASS | test_data/TD-TC-001294.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-001295 |  | PASS | test_data/TD-TC-001295.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-001296 |  | PASS | step 1: test_data/TD-TC-001296.step1.balance-inquiry.json; step 2: test_data/TD-TC-001296.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-001297 |  | PASS | test_data/TD-TC-001297.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-001298 |  | PASS | test_data/TD-TC-001298.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACTLESS | business_scenario | request | TC-001413 |  | PASS | test_data/TD-TC-001413.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-001308 |  | PASS | test_data/TD-TC-001308.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-001309 |  | PASS | step 1: test_data/TD-TC-001309.step1.balance-inquiry.json; step 2: test_data/TD-TC-001309.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_FALLBACK | business_scenario | request | TC-001310 |  | PASS | test_data/TD-TC-001310.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-001299 |  | PASS | test_data/TD-TC-001299.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-001300 |  | PASS | step 1: test_data/TD-TC-001300.step1.balance-inquiry.json; step 2: test_data/TD-TC-001300.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-001301 |  | PASS | test_data/TD-TC-001301.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-001305 |  | PASS | test_data/TD-TC-001305.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-001306 |  | PASS | step 1: test_data/TD-TC-001306.step1.balance-inquiry.json; step 2: test_data/TD-TC-001306.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MANUAL | business_scenario | request | TC-001307 |  | PASS | test_data/TD-TC-001307.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001238 |  | PASS | test_data/TD-TC-001238.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001239 |  | PASS | test_data/TD-TC-001239.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001240 |  | PASS | step 1: test_data/TD-TC-001240.step1.moto-auth-only.json; step 2: test_data/TD-TC-001240.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001241 |  | PASS | step 1: test_data/TD-TC-001241.step1.moto-auth-only.json; step 2: test_data/TD-TC-001241.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001242 |  | PASS | step 1: test_data/TD-TC-001242.step1.moto-auth-only.json; step 2: test_data/TD-TC-001242.step2.cancellation.json; step 3: test_data/TD-TC-001242.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001243 |  | PASS | step 1: test_data/TD-TC-001243.step1.moto-auth-only.json; step 2: test_data/TD-TC-001243.step2.cancellation.json; step 3: test_data/TD-TC-001243.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001244 |  | PASS | step 1: test_data/TD-TC-001244.step1.moto-auth-only.json; step 2: test_data/TD-TC-001244.step2.completion.json; step 3: test_data/TD-TC-001244.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001245 |  | PASS | step 1: test_data/TD-TC-001245.step1.moto-auth-only.json; step 2: test_data/TD-TC-001245.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001246 |  | PASS | step 1: test_data/TD-TC-001246.step1.moto-auth-only.json; step 2: test_data/TD-TC-001246.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001247 |  | PASS | test_data/TD-TC-001247.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE | business_scenario | request | TC-001248 |  | PASS | test_data/TD-TC-001248.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001221 |  | PASS | test_data/TD-TC-001221.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001222 |  | PASS | test_data/TD-TC-001222.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001223 |  | PASS | step 1: test_data/TD-TC-001223.step1.moto-auth-only.json; step 2: test_data/TD-TC-001223.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001224 |  | PASS | step 1: test_data/TD-TC-001224.step1.moto-auth-only.json; step 2: test_data/TD-TC-001224.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001225 |  | PASS | step 1: test_data/TD-TC-001225.step1.moto-auth-only.json; step 2: test_data/TD-TC-001225.step2.cancellation.json; step 3: test_data/TD-TC-001225.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001226 |  | PASS | step 1: test_data/TD-TC-001226.step1.moto-auth-only.json; step 2: test_data/TD-TC-001226.step2.cancellation.json; step 3: test_data/TD-TC-001226.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001227 |  | PASS | step 1: test_data/TD-TC-001227.step1.moto-auth-only.json; step 2: test_data/TD-TC-001227.step2.completion.json; step 3: test_data/TD-TC-001227.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001228 |  | PASS | step 1: test_data/TD-TC-001228.step1.moto-auth-only.json; step 2: test_data/TD-TC-001228.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001229 |  | PASS | step 1: test_data/TD-TC-001229.step1.moto-auth-only.json; step 2: test_data/TD-TC-001229.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001230 |  | PASS | test_data/TD-TC-001230.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001231 |  | PASS | test_data/TD-TC-001231.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001232 |  | PASS | test_data/TD-TC-001232.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001233 |  | PASS | test_data/TD-TC-001233.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001234 |  | PASS | test_data/TD-TC-001234.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001235 |  | PASS | test_data/TD-TC-001235.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001236 |  | PASS | test_data/TD-TC-001236.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-001237 |  | PASS | test_data/TD-TC-001237.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001061 |  | PASS | test_data/TD-TC-001061.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001062 |  | PASS | step 1: test_data/TD-TC-001062.step1.moto-purchase.json; step 2: test_data/TD-TC-001062.step2.moto-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001063 |  | PASS | step 1: test_data/TD-TC-001063.step1.moto-purchase.json; step 2: test_data/TD-TC-001063.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001064 |  | PASS | step 1: test_data/TD-TC-001064.step1.moto-purchase.json; step 2: test_data/TD-TC-001064.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001065 |  | PASS | step 1: test_data/TD-TC-001065.step1.moto-purchase.json; step 2: test_data/TD-TC-001065.step2.timeout-reversal.json; step 3: test_data/TD-TC-001065.step3.moto-purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001066 |  | PASS | step 1: test_data/TD-TC-001066.step1.moto-purchase.json; step 2: test_data/TD-TC-001066.step2.moto-reversal.json; step 3: test_data/TD-TC-001066.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001067 |  | PASS | step 1: test_data/TD-TC-001067.step1.moto-purchase.json; step 2: test_data/TD-TC-001067.step2.timeout-reversal.json; step 3: test_data/TD-TC-001067.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001068 |  | PASS | step 1: test_data/TD-TC-001068.step1.moto-purchase.json; step 2: test_data/TD-TC-001068.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001069 |  | PASS | test_data/TD-TC-001069.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001070 |  | PASS | test_data/TD-TC-001070.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-001051 |  | PASS | test_data/TD-TC-001051.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-001052 |  | PASS | step 1: test_data/TD-TC-001052.step1.moto-purchase.json; step 2: test_data/TD-TC-001052.step2.moto-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-001053 |  | PASS | step 1: test_data/TD-TC-001053.step1.moto-purchase.json; step 2: test_data/TD-TC-001053.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-001054 |  | PASS | step 1: test_data/TD-TC-001054.step1.moto-purchase.json; step 2: test_data/TD-TC-001054.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-001055 |  | PASS | step 1: test_data/TD-TC-001055.step1.moto-purchase.json; step 2: test_data/TD-TC-001055.step2.timeout-reversal.json; step 3: test_data/TD-TC-001055.step3.moto-purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-001056 |  | PASS | step 1: test_data/TD-TC-001056.step1.moto-purchase.json; step 2: test_data/TD-TC-001056.step2.moto-reversal.json; step 3: test_data/TD-TC-001056.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-001057 |  | PASS | step 1: test_data/TD-TC-001057.step1.moto-purchase.json; step 2: test_data/TD-TC-001057.step2.timeout-reversal.json; step 3: test_data/TD-TC-001057.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-001058 |  | PASS | step 1: test_data/TD-TC-001058.step1.moto-purchase.json; step 2: test_data/TD-TC-001058.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-001059 |  | PASS | test_data/TD-TC-001059.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-001060 |  | PASS | test_data/TD-TC-001060.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000821 |  | PASS | test_data/TD-TC-000821.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000823 |  | PASS | test_data/TD-TC-000823.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000824 |  | PASS | test_data/TD-TC-000824.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000825 |  | PASS | test_data/TD-TC-000825.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000826 |  | PASS | test_data/TD-TC-000826.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000827 |  | PASS | test_data/TD-TC-000827.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000829 |  | PASS | test_data/TD-TC-000829.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000830 |  | PASS | test_data/TD-TC-000830.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000831 |  | PASS | test_data/TD-TC-000831.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000832 |  | PASS | test_data/TD-TC-000832.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000838 |  | PASS | test_data/TD-TC-000838.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000839 |  | PASS | test_data/TD-TC-000839.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000840 |  | PASS | test_data/TD-TC-000840.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000841 |  | REJECT | test_data/TD-TC-000841.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000842 |  | REJECT | test_data/TD-TC-000842.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000843 |  | PASS | test_data/TD-TC-000843.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000844 |  | PASS | test_data/TD-TC-000844.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000845 |  | PASS | test_data/TD-TC-000845.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000846 |  | PASS | step 1: test_data/TD-TC-000846.step1.purchase.json; step 2: test_data/TD-TC-000846.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000847 |  | PASS | step 1: test_data/TD-TC-000847.step1.purchase.json; step 2: test_data/TD-TC-000847.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000848 |  | PASS | step 1: test_data/TD-TC-000848.step1.purchase.json; step 2: test_data/TD-TC-000848.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000849 |  | PASS | step 1: test_data/TD-TC-000849.step1.purchase.json; step 2: test_data/TD-TC-000849.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000850 |  | PASS | step 1: test_data/TD-TC-000850.step1.purchase.json; step 2: test_data/TD-TC-000850.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000851 |  | PASS | step 1: test_data/TD-TC-000851.step1.purchase.json; step 2: test_data/TD-TC-000851.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000852 |  | PASS | step 1: test_data/TD-TC-000852.step1.purchase.json; step 2: test_data/TD-TC-000852.step2.timeout-reversal.json; step 3: test_data/TD-TC-000852.step3.timeout-reversal.json; step 4: test_data/TD-TC-000852.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000853 |  | PASS | step 1: test_data/TD-TC-000853.step1.purchase.json; step 2: test_data/TD-TC-000853.step2.reversal.json; step 3: test_data/TD-TC-000853.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000854 |  | PASS | step 1: test_data/TD-TC-000854.step1.purchase.json; step 2: test_data/TD-TC-000854.step2.timeout-reversal.json; step 3: test_data/TD-TC-000854.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000855 |  | PASS | step 1: test_data/TD-TC-000855.step1.purchase.json; step 2: test_data/TD-TC-000855.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000857 |  | PASS | test_data/TD-TC-000857.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000858 |  | PASS | test_data/TD-TC-000858.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000859 |  | PASS | test_data/TD-TC-000859.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000860 |  | PASS | test_data/TD-TC-000860.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000861 |  | PASS | test_data/TD-TC-000861.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-000863 |  | PASS | test_data/TD-TC-000863.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5552 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001338 |  | PASS | test_data/TD-TC-001338.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001340 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001341 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001342 |  | PASS | step 1: test_data/TD-TC-001342.step1.purchase.json; step 2: test_data/TD-TC-001342.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001344 |  | PASS | test_data/TD-TC-001344.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001005 |  | PASS | test_data/TD-TC-001005.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001007 |  | PASS | test_data/TD-TC-001007.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001008 |  | PASS | test_data/TD-TC-001008.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001009 |  | PASS | test_data/TD-TC-001009.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001010 |  | PASS | test_data/TD-TC-001010.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001011 |  | PASS | test_data/TD-TC-001011.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001013 |  | PASS | test_data/TD-TC-001013.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001014 |  | PASS | test_data/TD-TC-001014.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001015 |  | PASS | test_data/TD-TC-001015.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001016 |  | PASS | test_data/TD-TC-001016.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001022 |  | PASS | test_data/TD-TC-001022.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001023 |  | PASS | test_data/TD-TC-001023.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001024 |  | PASS | test_data/TD-TC-001024.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001025 |  | REJECT | test_data/TD-TC-001025.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001026 |  | REJECT | test_data/TD-TC-001026.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001027 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001028 |  | PASS | test_data/TD-TC-001028.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001029 |  | PASS | test_data/TD-TC-001029.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001030 |  | PASS | test_data/TD-TC-001030.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001031 |  | PASS | step 1: test_data/TD-TC-001031.step1.purchase.json; step 2: test_data/TD-TC-001031.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001032 |  | PASS | step 1: test_data/TD-TC-001032.step1.purchase.json; step 2: test_data/TD-TC-001032.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001033 |  | PASS | step 1: test_data/TD-TC-001033.step1.purchase.json; step 2: test_data/TD-TC-001033.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001034 |  | PASS | step 1: test_data/TD-TC-001034.step1.purchase.json; step 2: test_data/TD-TC-001034.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001035 |  | PASS | step 1: test_data/TD-TC-001035.step1.purchase.json; step 2: test_data/TD-TC-001035.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001036 |  | PASS | step 1: test_data/TD-TC-001036.step1.purchase.json; step 2: test_data/TD-TC-001036.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001037 |  | PASS | step 1: test_data/TD-TC-001037.step1.purchase.json; step 2: test_data/TD-TC-001037.step2.timeout-reversal.json; step 3: test_data/TD-TC-001037.step3.timeout-reversal.json; step 4: test_data/TD-TC-001037.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001038 |  | PASS | step 1: test_data/TD-TC-001038.step1.purchase.json; step 2: test_data/TD-TC-001038.step2.reversal.json; step 3: test_data/TD-TC-001038.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001039 |  | PASS | step 1: test_data/TD-TC-001039.step1.purchase.json; step 2: test_data/TD-TC-001039.step2.timeout-reversal.json; step 3: test_data/TD-TC-001039.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001040 |  | PASS | step 1: test_data/TD-TC-001040.step1.purchase.json; step 2: test_data/TD-TC-001040.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001042 |  | PASS | test_data/TD-TC-001042.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001043 |  | PASS | test_data/TD-TC-001043.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001044 |  | PASS | test_data/TD-TC-001044.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001045 |  | PASS | test_data/TD-TC-001045.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001046 |  | PASS | test_data/TD-TC-001046.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-001048 |  | PASS | test_data/TD-TC-001048.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@MCC_5552 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001345 |  | PASS | test_data/TD-TC-001345.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001347 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001348 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001349 |  | PASS | step 1: test_data/TD-TC-001349.step1.purchase.json; step 2: test_data/TD-TC-001349.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001351 |  | PASS | test_data/TD-TC-001351.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000956 |  | PASS | test_data/TD-TC-000956.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000958 |  | PASS | test_data/TD-TC-000958.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000959 |  | PASS | test_data/TD-TC-000959.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000960 |  | PASS | test_data/TD-TC-000960.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000961 |  | PASS | test_data/TD-TC-000961.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000962 |  | PASS | test_data/TD-TC-000962.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000964 |  | PASS | test_data/TD-TC-000964.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000965 |  | PASS | test_data/TD-TC-000965.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000966 |  | PASS | test_data/TD-TC-000966.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000967 |  | PASS | test_data/TD-TC-000967.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000973 |  | PASS | test_data/TD-TC-000973.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000974 |  | PASS | test_data/TD-TC-000974.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000975 |  | PASS | test_data/TD-TC-000975.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000976 |  | PASS | test_data/TD-TC-000976.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000977 |  | PASS | test_data/TD-TC-000977.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000978 |  | PASS | test_data/TD-TC-000978.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000979 |  | PASS | test_data/TD-TC-000979.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000980 |  | REJECT | test_data/TD-TC-000980.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000981 |  | REJECT | test_data/TD-TC-000981.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000982 |  | PASS | test_data/TD-TC-000982.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000983 |  | PASS | test_data/TD-TC-000983.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000984 |  | PASS | test_data/TD-TC-000984.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000985 |  | PASS | step 1: test_data/TD-TC-000985.step1.purchase.json; step 2: test_data/TD-TC-000985.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000986 |  | PASS | step 1: test_data/TD-TC-000986.step1.purchase.json; step 2: test_data/TD-TC-000986.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000987 |  | PASS | step 1: test_data/TD-TC-000987.step1.purchase.json; step 2: test_data/TD-TC-000987.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000988 |  | PASS | step 1: test_data/TD-TC-000988.step1.purchase.json; step 2: test_data/TD-TC-000988.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000989 |  | PASS | step 1: test_data/TD-TC-000989.step1.purchase.json; step 2: test_data/TD-TC-000989.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000990 |  | PASS | step 1: test_data/TD-TC-000990.step1.purchase.json; step 2: test_data/TD-TC-000990.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000991 |  | PASS | step 1: test_data/TD-TC-000991.step1.purchase.json; step 2: test_data/TD-TC-000991.step2.timeout-reversal.json; step 3: test_data/TD-TC-000991.step3.timeout-reversal.json; step 4: test_data/TD-TC-000991.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000992 |  | PASS | step 1: test_data/TD-TC-000992.step1.purchase.json; step 2: test_data/TD-TC-000992.step2.reversal.json; step 3: test_data/TD-TC-000992.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000993 |  | PASS | step 1: test_data/TD-TC-000993.step1.purchase.json; step 2: test_data/TD-TC-000993.step2.timeout-reversal.json; step 3: test_data/TD-TC-000993.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000994 |  | PASS | step 1: test_data/TD-TC-000994.step1.purchase.json; step 2: test_data/TD-TC-000994.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000996 |  | PASS | test_data/TD-TC-000996.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000997 |  | PASS | test_data/TD-TC-000997.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000998 |  | PASS | test_data/TD-TC-000998.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-000999 |  | PASS | test_data/TD-TC-000999.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001000 |  | PASS | test_data/TD-TC-001000.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE | business_scenario | request | TC-001002 |  | PASS | test_data/TD-TC-001002.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000666 |  | PASS | test_data/TD-TC-000666.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000667 |  | PASS | test_data/TD-TC-000667.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000668 |  | PASS | test_data/TD-TC-000668.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000669 |  | PASS | test_data/TD-TC-000669.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000670 |  | PASS | test_data/TD-TC-000670.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000671 |  | PASS | test_data/TD-TC-000671.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000672 |  | PASS | test_data/TD-TC-000672.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000673 |  | PASS | test_data/TD-TC-000673.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000674 |  | PASS | test_data/TD-TC-000674.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000675 |  | PASS | test_data/TD-TC-000675.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000676 |  | PASS | test_data/TD-TC-000676.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000677 |  | PASS | test_data/TD-TC-000677.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000678 |  | PASS | test_data/TD-TC-000678.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000679 |  | PASS | test_data/TD-TC-000679.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000680 |  | PASS | test_data/TD-TC-000680.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000681 |  | PASS | test_data/TD-TC-000681.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000682 |  | PASS | test_data/TD-TC-000682.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000683 |  | PASS | test_data/TD-TC-000683.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000684 |  | PASS | test_data/TD-TC-000684.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000685 |  | PASS | test_data/TD-TC-000685.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000686 |  | REJECT | test_data/TD-TC-000686.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000687 |  | REJECT | test_data/TD-TC-000687.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000688 |  | PASS | test_data/TD-TC-000688.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000689 |  | PASS | test_data/TD-TC-000689.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000690 |  | PASS | test_data/TD-TC-000690.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000691 |  | PASS | test_data/TD-TC-000691.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000692 |  | PASS | test_data/TD-TC-000692.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000693 |  | PASS | step 1: test_data/TD-TC-000693.step1.purchase.json; step 2: test_data/TD-TC-000693.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000694 |  | PASS | step 1: test_data/TD-TC-000694.step1.purchase.json; step 2: test_data/TD-TC-000694.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000695 |  | PASS | step 1: test_data/TD-TC-000695.step1.purchase.json; step 2: test_data/TD-TC-000695.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000696 |  | PASS | step 1: test_data/TD-TC-000696.step1.purchase.json; step 2: test_data/TD-TC-000696.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000697 |  | PASS | step 1: test_data/TD-TC-000697.step1.purchase.json; step 2: test_data/TD-TC-000697.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000698 |  | PASS | step 1: test_data/TD-TC-000698.step1.purchase.json; step 2: test_data/TD-TC-000698.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000699 |  | PASS | step 1: test_data/TD-TC-000699.step1.purchase.json; step 2: test_data/TD-TC-000699.step2.timeout-reversal.json; step 3: test_data/TD-TC-000699.step3.timeout-reversal.json; step 4: test_data/TD-TC-000699.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000700 |  | PASS | step 1: test_data/TD-TC-000700.step1.purchase.json; step 2: test_data/TD-TC-000700.step2.reversal.json; step 3: test_data/TD-TC-000700.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000701 |  | PASS | step 1: test_data/TD-TC-000701.step1.purchase.json; step 2: test_data/TD-TC-000701.step2.timeout-reversal.json; step 3: test_data/TD-TC-000701.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000702 |  | PASS | step 1: test_data/TD-TC-000702.step1.purchase.json; step 2: test_data/TD-TC-000702.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000703 |  | PASS | test_data/TD-TC-000703.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000704 |  | PASS | test_data/TD-TC-000704.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000705 |  | PASS | test_data/TD-TC-000705.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000706 |  | PASS | test_data/TD-TC-000706.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000707 |  | PASS | test_data/TD-TC-000707.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000708 |  | PASS | test_data/TD-TC-000708.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000709 |  | PASS | test_data/TD-TC-000709.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000710 |  | PASS | test_data/TD-TC-000710.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000711 |  | REJECT | test_data/TD-TC-000711.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-000712 |  | REJECT | test_data/TD-TC-000712.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT | business_scenario | request | TC-001414 |  | PASS | test_data/TD-TC-001414.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@MCC_5542 | business_scenario | request | TC-001406 |  | PASS | test_data/TD-TC-001406.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@MCC_5552 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-001317 |  | PASS | test_data/TD-TC-001317.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-001318 |  | PASS | test_data/TD-TC-001318.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-001319 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-001320 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-001321 |  | PASS | step 1: test_data/TD-TC-001321.step1.purchase.json; step 2: test_data/TD-TC-001321.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-001322 |  | PASS | test_data/TD-TC-001322.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-001323 |  | PASS | test_data/TD-TC-001323.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000713 |  | PASS | test_data/TD-TC-000713.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000714 |  | PASS | test_data/TD-TC-000714.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000715 |  | PASS | test_data/TD-TC-000715.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000716 |  | PASS | test_data/TD-TC-000716.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000717 |  | PASS | test_data/TD-TC-000717.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000718 |  | PASS | test_data/TD-TC-000718.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000719 |  | PASS | test_data/TD-TC-000719.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000720 |  | PASS | test_data/TD-TC-000720.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000721 |  | PASS | test_data/TD-TC-000721.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000722 |  | PASS | test_data/TD-TC-000722.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000723 |  | PASS | test_data/TD-TC-000723.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000724 |  | PASS | test_data/TD-TC-000724.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000725 |  | PASS | test_data/TD-TC-000725.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000726 |  | PASS | test_data/TD-TC-000726.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000727 |  | PASS | test_data/TD-TC-000727.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000728 |  | PASS | test_data/TD-TC-000728.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000729 |  | PASS | test_data/TD-TC-000729.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000730 |  | PASS | test_data/TD-TC-000730.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000731 |  | PASS | test_data/TD-TC-000731.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000732 |  | PASS | test_data/TD-TC-000732.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000733 |  | REJECT | test_data/TD-TC-000733.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000734 |  | REJECT | test_data/TD-TC-000734.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000735 |  | PASS | test_data/TD-TC-000735.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000736 |  | PASS | test_data/TD-TC-000736.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000737 |  | PASS | test_data/TD-TC-000737.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000738 |  | PASS | test_data/TD-TC-000738.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000739 |  | PASS | step 1: test_data/TD-TC-000739.step1.purchase.json; step 2: test_data/TD-TC-000739.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000740 |  | PASS | step 1: test_data/TD-TC-000740.step1.purchase.json; step 2: test_data/TD-TC-000740.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000741 |  | PASS | step 1: test_data/TD-TC-000741.step1.purchase.json; step 2: test_data/TD-TC-000741.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000742 |  | PASS | step 1: test_data/TD-TC-000742.step1.purchase.json; step 2: test_data/TD-TC-000742.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000743 |  | PASS | step 1: test_data/TD-TC-000743.step1.purchase.json; step 2: test_data/TD-TC-000743.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000744 |  | PASS | step 1: test_data/TD-TC-000744.step1.purchase.json; step 2: test_data/TD-TC-000744.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000745 |  | PASS | step 1: test_data/TD-TC-000745.step1.purchase.json; step 2: test_data/TD-TC-000745.step2.timeout-reversal.json; step 3: test_data/TD-TC-000745.step3.timeout-reversal.json; step 4: test_data/TD-TC-000745.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000746 |  | PASS | step 1: test_data/TD-TC-000746.step1.purchase.json; step 2: test_data/TD-TC-000746.step2.reversal.json; step 3: test_data/TD-TC-000746.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000747 |  | PASS | step 1: test_data/TD-TC-000747.step1.purchase.json; step 2: test_data/TD-TC-000747.step2.timeout-reversal.json; step 3: test_data/TD-TC-000747.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000748 |  | PASS | step 1: test_data/TD-TC-000748.step1.purchase.json; step 2: test_data/TD-TC-000748.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000749 |  | PASS | test_data/TD-TC-000749.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000750 |  | PASS | test_data/TD-TC-000750.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000751 |  | PASS | test_data/TD-TC-000751.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000752 |  | PASS | test_data/TD-TC-000752.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000753 |  | PASS | test_data/TD-TC-000753.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000754 |  | PASS | test_data/TD-TC-000754.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000755 |  | PASS | test_data/TD-TC-000755.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000756 |  | PASS | test_data/TD-TC-000756.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000757 |  | REJECT | test_data/TD-TC-000757.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-000758 |  | REJECT | test_data/TD-TC-000758.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-001411 |  | PASS | test_data/TD-TC-001411.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@MCC_5542 | business_scenario | request | TC-001407 |  | PASS | test_data/TD-TC-001407.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@MCC_5552 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-001324 |  | PASS | test_data/TD-TC-001324.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-001325 |  | PASS | test_data/TD-TC-001325.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-001326 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-001327 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-001328 |  | PASS | step 1: test_data/TD-TC-001328.step1.purchase.json; step 2: test_data/TD-TC-001328.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-001329 |  | PASS | test_data/TD-TC-001329.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-001330 |  | PASS | test_data/TD-TC-001330.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000911 |  | PASS | test_data/TD-TC-000911.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000913 |  | PASS | test_data/TD-TC-000913.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000914 |  | PASS | test_data/TD-TC-000914.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000915 |  | PASS | test_data/TD-TC-000915.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000916 |  | PASS | test_data/TD-TC-000916.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000917 |  | PASS | test_data/TD-TC-000917.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000919 |  | PASS | test_data/TD-TC-000919.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000920 |  | PASS | test_data/TD-TC-000920.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000921 |  | PASS | test_data/TD-TC-000921.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000922 |  | PASS | test_data/TD-TC-000922.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000928 |  | PASS | test_data/TD-TC-000928.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000929 |  | PASS | test_data/TD-TC-000929.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000930 |  | PASS | test_data/TD-TC-000930.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000931 |  | REJECT | test_data/TD-TC-000931.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000932 |  | REJECT | test_data/TD-TC-000932.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000933 |  | PASS | test_data/TD-TC-000933.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000934 |  | PASS | test_data/TD-TC-000934.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000935 |  | PASS | test_data/TD-TC-000935.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000936 |  | PASS | step 1: test_data/TD-TC-000936.step1.purchase.json; step 2: test_data/TD-TC-000936.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000937 |  | PASS | step 1: test_data/TD-TC-000937.step1.purchase.json; step 2: test_data/TD-TC-000937.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000938 |  | PASS | step 1: test_data/TD-TC-000938.step1.purchase.json; step 2: test_data/TD-TC-000938.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000939 |  | PASS | step 1: test_data/TD-TC-000939.step1.purchase.json; step 2: test_data/TD-TC-000939.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000940 |  | PASS | step 1: test_data/TD-TC-000940.step1.purchase.json; step 2: test_data/TD-TC-000940.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000941 |  | PASS | step 1: test_data/TD-TC-000941.step1.purchase.json; step 2: test_data/TD-TC-000941.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000942 |  | PASS | step 1: test_data/TD-TC-000942.step1.purchase.json; step 2: test_data/TD-TC-000942.step2.timeout-reversal.json; step 3: test_data/TD-TC-000942.step3.timeout-reversal.json; step 4: test_data/TD-TC-000942.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000943 |  | PASS | step 1: test_data/TD-TC-000943.step1.purchase.json; step 2: test_data/TD-TC-000943.step2.reversal.json; step 3: test_data/TD-TC-000943.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000944 |  | PASS | step 1: test_data/TD-TC-000944.step1.purchase.json; step 2: test_data/TD-TC-000944.step2.timeout-reversal.json; step 3: test_data/TD-TC-000944.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000945 |  | PASS | step 1: test_data/TD-TC-000945.step1.purchase.json; step 2: test_data/TD-TC-000945.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000947 |  | PASS | test_data/TD-TC-000947.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000948 |  | PASS | test_data/TD-TC-000948.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000949 |  | PASS | test_data/TD-TC-000949.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000950 |  | PASS | test_data/TD-TC-000950.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000951 |  | PASS | test_data/TD-TC-000951.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-000953 |  | PASS | test_data/TD-TC-000953.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-001410 |  | PASS | test_data/TD-TC-001410.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK@MCC_5552 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000759 |  | PASS | test_data/TD-TC-000759.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000761 |  | PASS | test_data/TD-TC-000761.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000762 |  | PASS | test_data/TD-TC-000762.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000763 |  | PASS | test_data/TD-TC-000763.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000764 |  | PASS | test_data/TD-TC-000764.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000765 |  | PASS | test_data/TD-TC-000765.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000767 |  | PASS | test_data/TD-TC-000767.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000768 |  | PASS | test_data/TD-TC-000768.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000769 |  | PASS | test_data/TD-TC-000769.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000770 |  | PASS | test_data/TD-TC-000770.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000776 |  | PASS | test_data/TD-TC-000776.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000777 |  | PASS | test_data/TD-TC-000777.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000778 |  | PASS | test_data/TD-TC-000778.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000779 |  | PASS | test_data/TD-TC-000779.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000780 |  | REJECT | test_data/TD-TC-000780.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000781 |  | REJECT | test_data/TD-TC-000781.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000782 |  | PASS | test_data/TD-TC-000782.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000783 |  | PASS | test_data/TD-TC-000783.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000784 |  | PASS | test_data/TD-TC-000784.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000785 |  | PASS | test_data/TD-TC-000785.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000786 |  | PASS | test_data/TD-TC-000786.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000787 |  | PASS | step 1: test_data/TD-TC-000787.step1.purchase.json; step 2: test_data/TD-TC-000787.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000788 |  | PASS | step 1: test_data/TD-TC-000788.step1.purchase.json; step 2: test_data/TD-TC-000788.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000789 |  | PASS | step 1: test_data/TD-TC-000789.step1.purchase.json; step 2: test_data/TD-TC-000789.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000790 |  | PASS | step 1: test_data/TD-TC-000790.step1.purchase.json; step 2: test_data/TD-TC-000790.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000791 |  | PASS | step 1: test_data/TD-TC-000791.step1.purchase.json; step 2: test_data/TD-TC-000791.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000792 |  | PASS | step 1: test_data/TD-TC-000792.step1.purchase.json; step 2: test_data/TD-TC-000792.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000793 |  | PASS | step 1: test_data/TD-TC-000793.step1.purchase.json; step 2: test_data/TD-TC-000793.step2.timeout-reversal.json; step 3: test_data/TD-TC-000793.step3.timeout-reversal.json; step 4: test_data/TD-TC-000793.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000794 |  | PASS | step 1: test_data/TD-TC-000794.step1.purchase.json; step 2: test_data/TD-TC-000794.step2.reversal.json; step 3: test_data/TD-TC-000794.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000795 |  | PASS | step 1: test_data/TD-TC-000795.step1.purchase.json; step 2: test_data/TD-TC-000795.step2.timeout-reversal.json; step 3: test_data/TD-TC-000795.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000796 |  | PASS | step 1: test_data/TD-TC-000796.step1.purchase.json; step 2: test_data/TD-TC-000796.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000798 |  | PASS | test_data/TD-TC-000798.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000799 |  | PASS | test_data/TD-TC-000799.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000800 |  | PASS | test_data/TD-TC-000800.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000801 |  | PASS | test_data/TD-TC-000801.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000802 |  | PASS | test_data/TD-TC-000802.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000804 |  | PASS | test_data/TD-TC-000804.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000807 |  | PASS | test_data/TD-TC-000807.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000814 |  | PASS | test_data/TD-TC-000814.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE | business_scenario | request | TC-000820 |  | PASS | test_data/TD-TC-000820.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@MCC_5552 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001331 |  | PASS | test_data/TD-TC-001331.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001333 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001334 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001335 |  | PASS | step 1: test_data/TD-TC-001335.step1.purchase.json; step 2: test_data/TD-TC-001335.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-001337 |  | PASS | test_data/TD-TC-001337.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000866 |  | PASS | test_data/TD-TC-000866.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000868 |  | PASS | test_data/TD-TC-000868.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000869 |  | PASS | test_data/TD-TC-000869.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000870 |  | PASS | test_data/TD-TC-000870.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000871 |  | PASS | test_data/TD-TC-000871.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000872 |  | PASS | test_data/TD-TC-000872.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000874 |  | PASS | test_data/TD-TC-000874.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000875 |  | PASS | test_data/TD-TC-000875.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000876 |  | PASS | test_data/TD-TC-000876.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000877 |  | PASS | test_data/TD-TC-000877.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000883 |  | PASS | test_data/TD-TC-000883.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000884 |  | PASS | test_data/TD-TC-000884.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000885 |  | PASS | test_data/TD-TC-000885.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000886 |  | REJECT | test_data/TD-TC-000886.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000887 |  | REJECT | test_data/TD-TC-000887.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000888 |  | PASS | test_data/TD-TC-000888.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000889 |  | PASS | test_data/TD-TC-000889.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000890 |  | PASS | test_data/TD-TC-000890.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000891 |  | PASS | step 1: test_data/TD-TC-000891.step1.purchase.json; step 2: test_data/TD-TC-000891.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000892 |  | PASS | step 1: test_data/TD-TC-000892.step1.purchase.json; step 2: test_data/TD-TC-000892.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000893 |  | PASS | step 1: test_data/TD-TC-000893.step1.purchase.json; step 2: test_data/TD-TC-000893.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000894 |  | PASS | step 1: test_data/TD-TC-000894.step1.purchase.json; step 2: test_data/TD-TC-000894.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000895 |  | PASS | step 1: test_data/TD-TC-000895.step1.purchase.json; step 2: test_data/TD-TC-000895.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000896 |  | PASS | step 1: test_data/TD-TC-000896.step1.purchase.json; step 2: test_data/TD-TC-000896.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000897 |  | PASS | step 1: test_data/TD-TC-000897.step1.purchase.json; step 2: test_data/TD-TC-000897.step2.timeout-reversal.json; step 3: test_data/TD-TC-000897.step3.timeout-reversal.json; step 4: test_data/TD-TC-000897.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000898 |  | PASS | step 1: test_data/TD-TC-000898.step1.purchase.json; step 2: test_data/TD-TC-000898.step2.reversal.json; step 3: test_data/TD-TC-000898.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000899 |  | PASS | step 1: test_data/TD-TC-000899.step1.purchase.json; step 2: test_data/TD-TC-000899.step2.timeout-reversal.json; step 3: test_data/TD-TC-000899.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000900 |  | PASS | step 1: test_data/TD-TC-000900.step1.purchase.json; step 2: test_data/TD-TC-000900.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000902 |  | PASS | test_data/TD-TC-000902.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000903 |  | PASS | test_data/TD-TC-000903.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000904 |  | PASS | test_data/TD-TC-000904.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000905 |  | PASS | test_data/TD-TC-000905.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000906 |  | PASS | test_data/TD-TC-000906.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL | business_scenario | request | TC-000908 |  | PASS | test_data/TD-TC-000908.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL@MCC_5552 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001266 |  | PASS | test_data/TD-TC-001266.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001267 |  | PASS | step 1: test_data/TD-TC-001267.step1.return.json; step 2: test_data/TD-TC-001267.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001268 |  | PASS | step 1: test_data/TD-TC-001268.step1.return.json; step 2: test_data/TD-TC-001268.step2.void-return.json; step 3: test_data/TD-TC-001268.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001269 |  | PASS | step 1: test_data/TD-TC-001269.step1.return.json; step 2: test_data/TD-TC-001269.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-001270 |  | PASS | test_data/TD-TC-001270.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-001286 |  | PASS | test_data/TD-TC-001286.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-001287 |  | PASS | step 1: test_data/TD-TC-001287.step1.return.json; step 2: test_data/TD-TC-001287.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-001288 |  | PASS | step 1: test_data/TD-TC-001288.step1.return.json; step 2: test_data/TD-TC-001288.step2.void-return.json; step 3: test_data/TD-TC-001288.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-001289 |  | PASS | step 1: test_data/TD-TC-001289.step1.return.json; step 2: test_data/TD-TC-001289.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-001290 |  | PASS | test_data/TD-TC-001290.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-CREDENTIAL_ON_FILE | business_scenario | request | TC-001281 |  | PASS | test_data/TD-TC-001281.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-CREDENTIAL_ON_FILE | business_scenario | request | TC-001282 |  | PASS | step 1: test_data/TD-TC-001282.step1.return.json; step 2: test_data/TD-TC-001282.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-CREDENTIAL_ON_FILE | business_scenario | request | TC-001283 |  | PASS | step 1: test_data/TD-TC-001283.step1.return.json; step 2: test_data/TD-TC-001283.step2.void-return.json; step 3: test_data/TD-TC-001283.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-CREDENTIAL_ON_FILE | business_scenario | request | TC-001284 |  | PASS | step 1: test_data/TD-TC-001284.step1.return.json; step 2: test_data/TD-TC-001284.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-CREDENTIAL_ON_FILE | business_scenario | request | TC-001285 |  | PASS | test_data/TD-TC-001285.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACT | business_scenario | request | TC-001249 |  | PASS | test_data/TD-TC-001249.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACT | business_scenario | request | TC-001250 |  | PASS | step 1: test_data/TD-TC-001250.step1.return.json; step 2: test_data/TD-TC-001250.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACT | business_scenario | request | TC-001251 |  | PASS | step 1: test_data/TD-TC-001251.step1.return.json; step 2: test_data/TD-TC-001251.step2.void-return.json; step 3: test_data/TD-TC-001251.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACT | business_scenario | request | TC-001252 |  | PASS | step 1: test_data/TD-TC-001252.step1.return.json; step 2: test_data/TD-TC-001252.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACT | business_scenario | request | TC-001253 |  | PASS | test_data/TD-TC-001253.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACT | business_scenario | request | TC-001254 |  | PASS | test_data/TD-TC-001254.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACT | business_scenario | request | TC-001412 |  | PASS | test_data/TD-TC-001412.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-001255 |  | PASS | test_data/TD-TC-001255.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-001256 |  | PASS | step 1: test_data/TD-TC-001256.step1.return.json; step 2: test_data/TD-TC-001256.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-001257 |  | PASS | step 1: test_data/TD-TC-001257.step1.return.json; step 2: test_data/TD-TC-001257.step2.void-return.json; step 3: test_data/TD-TC-001257.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-001258 |  | PASS | step 1: test_data/TD-TC-001258.step1.return.json; step 2: test_data/TD-TC-001258.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-001259 |  | PASS | test_data/TD-TC-001259.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-001260 |  | PASS | test_data/TD-TC-001260.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-001409 |  | PASS | test_data/TD-TC-001409.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_FALLBACK | business_scenario | request | TC-001276 |  | PASS | test_data/TD-TC-001276.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_FALLBACK | business_scenario | request | TC-001277 |  | PASS | step 1: test_data/TD-TC-001277.step1.return.json; step 2: test_data/TD-TC-001277.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_FALLBACK | business_scenario | request | TC-001278 |  | PASS | step 1: test_data/TD-TC-001278.step1.return.json; step 2: test_data/TD-TC-001278.step2.void-return.json; step 3: test_data/TD-TC-001278.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_FALLBACK | business_scenario | request | TC-001279 |  | PASS | step 1: test_data/TD-TC-001279.step1.return.json; step 2: test_data/TD-TC-001279.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_FALLBACK | business_scenario | request | TC-001280 |  | PASS | test_data/TD-TC-001280.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-MAGSTRIPE | business_scenario | request | TC-001261 |  | PASS | test_data/TD-TC-001261.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-MAGSTRIPE | business_scenario | request | TC-001262 |  | PASS | step 1: test_data/TD-TC-001262.step1.return.json; step 2: test_data/TD-TC-001262.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-MAGSTRIPE | business_scenario | request | TC-001263 |  | PASS | step 1: test_data/TD-TC-001263.step1.return.json; step 2: test_data/TD-TC-001263.step2.void-return.json; step 3: test_data/TD-TC-001263.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-MAGSTRIPE | business_scenario | request | TC-001264 |  | PASS | step 1: test_data/TD-TC-001264.step1.return.json; step 2: test_data/TD-TC-001264.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-MAGSTRIPE | business_scenario | request | TC-001265 |  | PASS | test_data/TD-TC-001265.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-MANUAL | business_scenario | request | TC-001271 |  | PASS | test_data/TD-TC-001271.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-MANUAL | business_scenario | request | TC-001272 |  | PASS | step 1: test_data/TD-TC-001272.step1.return.json; step 2: test_data/TD-TC-001272.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-MANUAL | business_scenario | request | TC-001273 |  | PASS | step 1: test_data/TD-TC-001273.step1.return.json; step 2: test_data/TD-TC-001273.step2.void-return.json; step 3: test_data/TD-TC-001273.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-MANUAL | business_scenario | request | TC-001274 |  | PASS | step 1: test_data/TD-TC-001274.step1.return.json; step 2: test_data/TD-TC-001274.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-MANUAL | business_scenario | request | TC-001275 |  | PASS | test_data/TD-TC-001275.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B657F386 | BUYPASS ATL105 Visa Credit | TS-ATL105-CREDIT-VISA-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-B657F386 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Visa Credit
Segment `UNMAPPED` · Source page 511 · Derivation `business_requirement`

- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001131** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001131 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001131.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001132** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001132 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001132.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001133** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001133 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001133.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001134** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001134 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001134.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001134.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001134.step2.cancellation.json`
  - **TC-001135** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001135 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001135.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001135.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001135.step2.completion.json`
  - **TC-001136** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001136 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001136.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001136.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001136.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-001136.step3.reversal.json`
  - **TC-001137** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001137 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001137.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001137.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001137.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001137.step3.timeout-reversal.json`
  - **TC-001138** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001138 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001138.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001138.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001138.step2.completion.json`
  - **TC-001139** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001139 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001139.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001139.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001139.step2.completion.json`
  - **TC-001140** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001140 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001140.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001140.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001140.step2.cancellation.json`
  - **TC-001141** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001141 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001141.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001141.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-001141.step2.split-tender.json`
  - **TC-001142** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001142 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001142.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001142.step1.auth-only.json`
    - Step 2 (auth_only, Authorization Only): `test_data/TD-TC-001142.step2.auth-only.json`
    - Step 3 (completion, Purchase/Capture): `test_data/TD-TC-001142.step3.completion.json`
  - **TC-001143** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001143 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001143.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001143.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001143.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-001143.step3.cancellation.json`
  - **TC-001144** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001144 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001144.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001144.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001144.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001144.step3.totals.json`
  - **TC-001145** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001145 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001145.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001145.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001145.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001145.step3.totals.json`
  - **TC-001146** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001146 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001146.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001146.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001146.step2.totals.json`
  - **TC-001147** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001147 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001147.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001147.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001147.step2.completion.json`
  - **TC-001148** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001148 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001148.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001386** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001386 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001386.json` — 4 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-001387** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001387 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001387.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001387.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001387.step2.cancellation.json`
  - **TC-001388** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001388 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001388.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001388.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001388.step2.completion.json`
  - **TC-001389** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001389 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001389.step1.auth-only.json` — 4 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001389.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001389.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001389.step3.timeout-reversal.json`
  - **TC-001390** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001390 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001390.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001390.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001390.step2.completion.json`
  - **TC-001391** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001391 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001391.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001391.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001391.step2.completion.json`
  - **TC-001392** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001392 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001392.step1.auth-only.json` — 4 segments, 72 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001392.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001392.step2.cancellation.json`
  - **TC-001393** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001393 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001393.step1.auth-only.json` — 4 segments, 71 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001393.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-001393.step2.split-tender.json`
  - **TC-001394** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001394 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001394.step1.auth-only.json` — 4 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001394.step1.auth-only.json`
    - Step 2 (auth_only, Authorization Only): `test_data/TD-TC-001394.step2.auth-only.json`
    - Step 3 (completion, Purchase/Capture): `test_data/TD-TC-001394.step3.completion.json`
  - **TC-001395** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe — TC-001395 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001395.step1.auth-only.json` — 4 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001395.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001395.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-001395.step3.cancellation.json`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-UNATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001203** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001203 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001203.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001204** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001204 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001204.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001205** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001205 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001205.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001206** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001206 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001206.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001206.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001206.step2.cancellation.json`
  - **TC-001207** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001207 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001207.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001207.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001207.step2.completion.json`
  - **TC-001208** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001208 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001208.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001208.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001208.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-001208.step3.reversal.json`
  - **TC-001209** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001209 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001209.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001209.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001209.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001209.step3.timeout-reversal.json`
  - **TC-001210** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001210 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001210.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001210.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001210.step2.completion.json`
  - **TC-001211** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001211 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001211.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001211.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001211.step2.completion.json`
  - **TC-001212** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001212 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001212.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001212.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001212.step2.cancellation.json`
  - **TC-001213** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001213 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001213.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001213.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-001213.step2.split-tender.json`
  - **TC-001214** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001214 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001214.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001214.step1.auth-only.json`
    - Step 2 (auth_only, Authorization Only): `test_data/TD-TC-001214.step2.auth-only.json`
    - Step 3 (completion, Purchase/Capture): `test_data/TD-TC-001214.step3.completion.json`
  - **TC-001215** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001215 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001215.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001215.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001215.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-001215.step3.cancellation.json`
  - **TC-001216** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001216 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001216.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001216.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001216.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001216.step3.totals.json`
  - **TC-001217** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001217 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001217.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001217.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001217.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001217.step3.totals.json`
  - **TC-001218** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001218 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001218.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001218.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001218.step2.totals.json`
  - **TC-001219** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001219 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001219.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001219.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001219.step2.completion.json`
  - **TC-001220** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001220 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001220.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001396** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001396 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001396.json` — 4 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-001397** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001397 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001397.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001397.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001397.step2.cancellation.json`
  - **TC-001398** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001398 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001398.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001398.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001398.step2.completion.json`
  - **TC-001399** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001399 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001399.step1.auth-only.json` — 4 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001399.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001399.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001399.step3.timeout-reversal.json`
  - **TC-001400** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001400 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001400.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001400.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001400.step2.completion.json`
  - **TC-001401** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001401 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001401.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001401.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001401.step2.completion.json`
  - **TC-001402** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001402 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001402.step1.auth-only.json` — 4 segments, 72 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001402.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001402.step2.cancellation.json`
  - **TC-001403** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001403.step1.auth-only.json` — 4 segments, 71 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001403.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-001403.step2.split-tender.json`
  - **TC-001404** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001404 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001404.step1.auth-only.json` — 4 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001404.step1.auth-only.json`
    - Step 2 (auth_only, Authorization Only): `test_data/TD-TC-001404.step2.auth-only.json`
    - Step 3 (completion, Purchase/Capture): `test_data/TD-TC-001404.step3.completion.json`
  - **TC-001405** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device — TC-001405 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001405.step1.auth-only.json` — 4 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001405.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001405.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-001405.step3.cancellation.json`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-UNATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-CREDENTIAL_ON_FILE** — BUYPASS ATL105 Visa Credit Authorization Only – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001185** — BUYPASS ATL105 Visa Credit Authorization Only – Credential on File — TC-001185 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001185.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001186** — BUYPASS ATL105 Visa Credit Authorization Only – Credential on File — TC-001186 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001186.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001187** — BUYPASS ATL105 Visa Credit Authorization Only – Credential on File — TC-001187 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001187.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001188** — BUYPASS ATL105 Visa Credit Authorization Only – Credential on File — TC-001188 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001188.step1.auth-only.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001188.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001188.step2.cancellation.json`
  - **TC-001189** — BUYPASS ATL105 Visa Credit Authorization Only – Credential on File — TC-001189 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001189.step1.auth-only.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001189.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001189.step2.completion.json`
  - **TC-001190** — BUYPASS ATL105 Visa Credit Authorization Only – Credential on File — TC-001190 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001190.step1.auth-only.json` — 3 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001190.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001190.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-001190.step3.reversal.json`
  - **TC-001191** — BUYPASS ATL105 Visa Credit Authorization Only – Credential on File — TC-001191 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001191.step1.auth-only.json` — 3 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001191.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001191.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001191.step3.timeout-reversal.json`
  - **TC-001192** — BUYPASS ATL105 Visa Credit Authorization Only – Credential on File — TC-001192 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001192.step1.auth-only.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001192.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001192.step2.completion.json`
  - **TC-001193** — BUYPASS ATL105 Visa Credit Authorization Only – Credential on File — TC-001193 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001193.step1.auth-only.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001193.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001193.step2.completion.json`
  - **TC-001194** — BUYPASS ATL105 Visa Credit Authorization Only – Credential on File — TC-001194 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001194.step1.auth-only.json` — 3 segments, 72 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001194.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001194.step2.cancellation.json`
  - **TC-001195** — BUYPASS ATL105 Visa Credit Authorization Only – Credential on File — TC-001195 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001195.step1.auth-only.json` — 3 segments, 71 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001195.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-001195.step2.split-tender.json`
  - **TC-001196** — BUYPASS ATL105 Visa Credit Authorization Only – Credential on File — TC-001196 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001196.step1.auth-only.json` — 3 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001196.step1.auth-only.json`
    - Step 2 (auth_only, Authorization Only): `test_data/TD-TC-001196.step2.auth-only.json`
    - Step 3 (completion, Purchase/Capture): `test_data/TD-TC-001196.step3.completion.json`
  - **TC-001197** — BUYPASS ATL105 Visa Credit Authorization Only – Credential on File — TC-001197 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001197.step1.auth-only.json` — 3 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001197.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001197.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-001197.step3.cancellation.json`
  - **TC-001198** — BUYPASS ATL105 Visa Credit Authorization Only – Credential on File — TC-001198 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001198.step1.auth-only.json` — 4 segments, 86 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001198.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001198.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001198.step3.totals.json`
  - **TC-001199** — BUYPASS ATL105 Visa Credit Authorization Only – Credential on File — TC-001199 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001199.step1.auth-only.json` — 4 segments, 89 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001199.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001199.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001199.step3.totals.json`
  - **TC-001200** — BUYPASS ATL105 Visa Credit Authorization Only – Credential on File — TC-001200 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001200.step1.auth-only.json` — 4 segments, 53 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001200.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001200.step2.totals.json`
  - **TC-001201** — BUYPASS ATL105 Visa Credit Authorization Only – Credential on File — TC-001201 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001201.step1.auth-only.json` — 3 segments, 72 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001201.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001201.step2.completion.json`
  - **TC-001202** — BUYPASS ATL105 Visa Credit Authorization Only – Credential on File — TC-001202 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001202.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001071** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001071 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001071.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001072** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001072 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001072.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001073** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001073 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001073.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001074** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001074 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001074.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001074.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001074.step2.cancellation.json`
  - **TC-001075** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001075 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001075.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001075.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001075.step2.completion.json`
  - **TC-001076** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001076 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001076.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001076.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001076.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-001076.step3.reversal.json`
  - **TC-001077** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001077 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001077.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001077.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001077.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001077.step3.timeout-reversal.json`
  - **TC-001078** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001078 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001078.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001078.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001078.step2.completion.json`
  - **TC-001079** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001079 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001079.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001079.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001079.step2.completion.json`
  - **TC-001080** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001080 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001080.step1.auth-only.json` — 4 segments, 66 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001080.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001080.step2.cancellation.json`
  - **TC-001081** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001081 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001081.step1.auth-only.json` — 4 segments, 77 elements (24 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001081.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-001081.step2.split-tender.json`
  - **TC-001082** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001082 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001082.step1.auth-only.json` — 4 segments, 69 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001082.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001082.step2.completion.json`
  - **TC-001083** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001083 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001083.step1.auth-only.json` — 4 segments, 69 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001083.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001083.step2.completion.json`
  - **TC-001084** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001084 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001084.step1.auth-only.json` — 4 segments, 105 elements (33 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001084.step1.auth-only.json`
    - Step 2 (auth_only, Authorization Only): `test_data/TD-TC-001084.step2.auth-only.json`
    - Step 3 (completion, Purchase/Capture): `test_data/TD-TC-001084.step3.completion.json`
  - **TC-001085** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001085 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001085.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001085.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001085.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-001085.step3.cancellation.json`
  - **TC-001086** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001086 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001086.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001086.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001086.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001086.step3.totals.json`
  - **TC-001087** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001087 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001087.step1.auth-only.json` — 5 segments, 83 elements (30 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001087.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001087.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001087.step3.totals.json`
  - **TC-001088** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001088 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001088.step1.auth-only.json` — 5 segments, 56 elements (17 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001088.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001088.step2.totals.json`
  - **TC-001089** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001089 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001089.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001090** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001090 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001090.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001090.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001090.step2.completion.json`
  - **TC-001091** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001091 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001091.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001352** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001352 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001352.json` — 5 segments, 48 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-001353** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001353 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001353.step1.auth-only.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001353.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001353.step2.cancellation.json`
  - **TC-001354** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001354 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001354.step1.auth-only.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001354.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001354.step2.completion.json`
  - **TC-001355** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001355 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001355.step1.auth-only.json` — 5 segments, 120 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001355.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001355.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001355.step3.timeout-reversal.json`
  - **TC-001356** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001356.step1.auth-only.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001356.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001356.step2.completion.json`
  - **TC-001357** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001357 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001357.step1.auth-only.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001357.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001357.step2.completion.json`
  - **TC-001358** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001358 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001358.step1.auth-only.json` — 5 segments, 84 elements (25 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001358.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001358.step2.cancellation.json`
  - **TC-001359** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001359 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001359.step1.auth-only.json` — 5 segments, 95 elements (27 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001359.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-001359.step2.split-tender.json`
  - **TC-001360** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001360 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001360.step1.auth-only.json` — 5 segments, 87 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001360.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001360.step2.completion.json`
  - **TC-001361** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001361 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001361.step1.auth-only.json` — 5 segments, 87 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001361.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001361.step2.completion.json`
  - **TC-001362** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001362 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001362.step1.auth-only.json` — 5 segments, 132 elements (33 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001362.step1.auth-only.json`
    - Step 2 (auth_only, Authorization Only): `test_data/TD-TC-001362.step2.auth-only.json`
    - Step 3 (completion, Purchase/Capture): `test_data/TD-TC-001362.step3.completion.json`
  - **TC-001363** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip — TC-001363 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001363.step1.auth-only.json` — 5 segments, 120 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001363.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001363.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-001363.step3.cancellation.json`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACT@UTILITIES-UNATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001092** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001092 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001092.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001093** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001093 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001093.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001094** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001094 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001094.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001095** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001095 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001095.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001095.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001095.step2.cancellation.json`
  - **TC-001096** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001096 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001096.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001096.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001096.step2.completion.json`
  - **TC-001097** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001097 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001097.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001097.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001097.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-001097.step3.reversal.json`
  - **TC-001098** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001098 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001098.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001098.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001098.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001098.step3.timeout-reversal.json`
  - **TC-001099** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001099 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001099.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001099.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001099.step2.completion.json`
  - **TC-001100** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001100 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001100.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001100.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001100.step2.completion.json`
  - **TC-001101** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001101 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001101.step1.auth-only.json` — 4 segments, 66 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001101.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001101.step2.cancellation.json`
  - **TC-001102** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001102 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001102.step1.auth-only.json` — 4 segments, 77 elements (24 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001102.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-001102.step2.split-tender.json`
  - **TC-001103** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001103 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001103.step1.auth-only.json` — 4 segments, 69 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001103.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001103.step2.completion.json`
  - **TC-001104** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001104 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001104.step1.auth-only.json` — 4 segments, 69 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001104.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001104.step2.completion.json`
  - **TC-001105** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001105 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001105.step1.auth-only.json` — 4 segments, 105 elements (33 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001105.step1.auth-only.json`
    - Step 2 (auth_only, Authorization Only): `test_data/TD-TC-001105.step2.auth-only.json`
    - Step 3 (completion, Purchase/Capture): `test_data/TD-TC-001105.step3.completion.json`
  - **TC-001106** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001106 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001106.step1.auth-only.json` — 4 segments, 93 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001106.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001106.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-001106.step3.cancellation.json`
  - **TC-001107** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001107 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001107.step1.auth-only.json` — 5 segments, 80 elements (26 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001107.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001107.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001107.step3.totals.json`
  - **TC-001108** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001108 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001108.step1.auth-only.json` — 5 segments, 83 elements (30 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001108.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001108.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001108.step3.totals.json`
  - **TC-001109** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001109 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001109.step1.auth-only.json` — 5 segments, 56 elements (17 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001109.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001109.step2.totals.json`
  - **TC-001110** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001110 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001110.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001111** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001111 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001111.step1.auth-only.json` — 4 segments, 66 elements (21 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001111.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001111.step2.completion.json`
  - **TC-001112** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001112 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001112.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001364** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001364 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001364.json` — 5 segments, 48 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-001365** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001365 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001365.step1.auth-only.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001365.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001365.step2.cancellation.json`
  - **TC-001366** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001366 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001366.step1.auth-only.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001366.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001366.step2.completion.json`
  - **TC-001367** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001367 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001367.step1.auth-only.json` — 5 segments, 120 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001367.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001367.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001367.step3.timeout-reversal.json`
  - **TC-001368** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001368 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001368.step1.auth-only.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001368.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001368.step2.completion.json`
  - **TC-001369** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001369 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001369.step1.auth-only.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001369.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001369.step2.completion.json`
  - **TC-001370** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001370 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001370.step1.auth-only.json` — 5 segments, 84 elements (25 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001370.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001370.step2.cancellation.json`
  - **TC-001371** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001371 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001371.step1.auth-only.json` — 5 segments, 95 elements (27 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001371.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-001371.step2.split-tender.json`
  - **TC-001372** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001372 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001372.step1.auth-only.json` — 5 segments, 87 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001372.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001372.step2.completion.json`
  - **TC-001373** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001373 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001373.step1.auth-only.json` — 5 segments, 87 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001373.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001373.step2.completion.json`
  - **TC-001374** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001374 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001374.step1.auth-only.json` — 5 segments, 132 elements (33 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001374.step1.auth-only.json`
    - Step 2 (auth_only, Authorization Only): `test_data/TD-TC-001374.step2.auth-only.json`
    - Step 3 (completion, Purchase/Capture): `test_data/TD-TC-001374.step3.completion.json`
  - **TC-001375** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip — TC-001375 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001375.step1.auth-only.json` — 5 segments, 120 elements (30 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001375.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001375.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-001375.step3.cancellation.json`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-UNATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001167** — BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback — TC-001167 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001167.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001168** — BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback — TC-001168 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001168.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001169** — BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback — TC-001169 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001169.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001170** — BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback — TC-001170 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001170.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001170.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001170.step2.cancellation.json`
  - **TC-001171** — BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback — TC-001171 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001171.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001171.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001171.step2.completion.json`
  - **TC-001172** — BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback — TC-001172 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001172.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001172.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001172.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-001172.step3.reversal.json`
  - **TC-001173** — BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback — TC-001173 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001173.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001173.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001173.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001173.step3.timeout-reversal.json`
  - **TC-001174** — BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback — TC-001174 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001174.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001174.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001174.step2.completion.json`
  - **TC-001175** — BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback — TC-001175 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001175.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001175.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001175.step2.completion.json`
  - **TC-001176** — BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback — TC-001176 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001176.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001176.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001176.step2.cancellation.json`
  - **TC-001177** — BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback — TC-001177 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001177.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001177.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-001177.step2.split-tender.json`
  - **TC-001178** — BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback — TC-001178 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001178.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001178.step1.auth-only.json`
    - Step 2 (auth_only, Authorization Only): `test_data/TD-TC-001178.step2.auth-only.json`
    - Step 3 (completion, Purchase/Capture): `test_data/TD-TC-001178.step3.completion.json`
  - **TC-001179** — BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback — TC-001179 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001179.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001179.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001179.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-001179.step3.cancellation.json`
  - **TC-001180** — BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback — TC-001180 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001180.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001180.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001180.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001180.step3.totals.json`
  - **TC-001181** — BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback — TC-001181 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001181.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001181.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001181.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001181.step3.totals.json`
  - **TC-001182** — BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback — TC-001182 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001182.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001182.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001182.step2.totals.json`
  - **TC-001183** — BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback — TC-001183 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001183.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001183.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001183.step2.completion.json`
  - **TC-001184** — BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback — TC-001184 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001184.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001113** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001113 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001113.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001114** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001114 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001114.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001115** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001115 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001115.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001116** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001116 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001116.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001116.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001116.step2.cancellation.json`
  - **TC-001117** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001117 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001117.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001117.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001117.step2.completion.json`
  - **TC-001118** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001118 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001118.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001118.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001118.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-001118.step3.reversal.json`
  - **TC-001119** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001119 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001119.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001119.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001119.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001119.step3.timeout-reversal.json`
  - **TC-001120** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001120 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001120.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001120.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001120.step2.completion.json`
  - **TC-001121** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001121 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001121.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001121.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001121.step2.completion.json`
  - **TC-001122** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001122 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001122.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001122.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001122.step2.cancellation.json`
  - **TC-001123** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001123 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001123.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001123.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-001123.step2.split-tender.json`
  - **TC-001124** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001124 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001124.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001124.step1.auth-only.json`
    - Step 2 (auth_only, Authorization Only): `test_data/TD-TC-001124.step2.auth-only.json`
    - Step 3 (completion, Purchase/Capture): `test_data/TD-TC-001124.step3.completion.json`
  - **TC-001125** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001125 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001125.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001125.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001125.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-001125.step3.cancellation.json`
  - **TC-001126** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001126 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001126.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001126.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001126.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001126.step3.totals.json`
  - **TC-001127** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001127 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001127.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001127.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001127.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001127.step3.totals.json`
  - **TC-001128** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001128 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001128.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001128.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001128.step2.totals.json`
  - **TC-001129** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001129 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001129.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001129.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001129.step2.completion.json`
  - **TC-001130** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001130 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001130.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001376** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001376 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001376.json` — 4 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-001377** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001377 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001377.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001377.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001377.step2.cancellation.json`
  - **TC-001378** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001378 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001378.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001378.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001378.step2.completion.json`
  - **TC-001379** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001379 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001379.step1.auth-only.json` — 4 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001379.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001379.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001379.step3.timeout-reversal.json`
  - **TC-001380** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001380 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001380.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001380.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001380.step2.completion.json`
  - **TC-001381** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001381 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001381.step1.auth-only.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001381.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001381.step2.completion.json`
  - **TC-001382** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001382 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001382.step1.auth-only.json` — 4 segments, 72 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001382.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001382.step2.cancellation.json`
  - **TC-001383** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001383 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001383.step1.auth-only.json` — 4 segments, 71 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001383.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-001383.step2.split-tender.json`
  - **TC-001384** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001384 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001384.step1.auth-only.json` — 4 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001384.step1.auth-only.json`
    - Step 2 (auth_only, Authorization Only): `test_data/TD-TC-001384.step2.auth-only.json`
    - Step 3 (completion, Purchase/Capture): `test_data/TD-TC-001384.step3.completion.json`
  - **TC-001385** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe — TC-001385 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001385.step1.auth-only.json` — 4 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001385.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001385.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-001385.step3.cancellation.json`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-MAGSTRIPE@UTILITIES-UNATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL** — BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001149** — BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed — TC-001149 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001149.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001150** — BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed — TC-001150 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001150.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001151** — BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed — TC-001151 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001151.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001152** — BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed — TC-001152 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001152.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001152.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001152.step2.cancellation.json`
  - **TC-001153** — BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed — TC-001153 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001153.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001153.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001153.step2.completion.json`
  - **TC-001154** — BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed — TC-001154 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001154.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001154.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001154.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-001154.step3.reversal.json`
  - **TC-001155** — BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed — TC-001155 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001155.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001155.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001155.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001155.step3.timeout-reversal.json`
  - **TC-001156** — BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed — TC-001156 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001156.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001156.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001156.step2.completion.json`
  - **TC-001157** — BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed — TC-001157 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001157.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001157.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001157.step2.completion.json`
  - **TC-001158** — BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed — TC-001158 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001158.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001158.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001158.step2.cancellation.json`
  - **TC-001159** — BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed — TC-001159 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001159.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001159.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-001159.step2.split-tender.json`
  - **TC-001160** — BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed — TC-001160 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001160.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001160.step1.auth-only.json`
    - Step 2 (auth_only, Authorization Only): `test_data/TD-TC-001160.step2.auth-only.json`
    - Step 3 (completion, Purchase/Capture): `test_data/TD-TC-001160.step3.completion.json`
  - **TC-001161** — BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed — TC-001161 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001161.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001161.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001161.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-001161.step3.cancellation.json`
  - **TC-001162** — BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed — TC-001162 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001162.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001162.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001162.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001162.step3.totals.json`
  - **TC-001163** — BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed — TC-001163 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001163.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001163.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001163.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001163.step3.totals.json`
  - **TC-001164** — BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed — TC-001164 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001164.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001164.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001164.step2.totals.json`
  - **TC-001165** — BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed — TC-001165 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001165.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-001165.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-001165.step2.completion.json`
  - **TC-001166** — BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed — TC-001166 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001166.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001302** — BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Magnetic Stripe — TC-001302 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001302.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-001303** — BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Magnetic Stripe — TC-001303 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001303.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-001303.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001303.step2.totals.json`
  - **TC-001304** — BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Magnetic Stripe — TC-001304 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001304.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-001408** — BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Magnetic Stripe — TC-001408 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001408.json` — 2 segments, 10 elements (1 provisional, 0 awaiting client value)
    - Key values: `111.SegmentLength = 026` (spec_derived, pNone); `111.SegmentType = 111` (spec_derived, pNone); `111.VariableInformation = 911` (spec_derived, pNone); `111.VariableInformationIndicator = 005` (spec_derived, pNone); `111.VariableInformationIndicator = 031` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001314** — BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Mobile Commerce Device — TC-001314 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001314.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-001315** — BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Mobile Commerce Device — TC-001315 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001315.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-001315.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001315.step2.totals.json`
  - **TC-001316** — BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Mobile Commerce Device — TC-001316 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001316.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-CREDENTIAL_ON_FILE** — BUYPASS ATL105 Visa Credit Balance Inquiry – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001311** — BUYPASS ATL105 Visa Credit Balance Inquiry – Credential on File — TC-001311 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001311.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-001312** — BUYPASS ATL105 Visa Credit Balance Inquiry – Credential on File — TC-001312 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001312.step1.balance-inquiry.json` — 4 segments, 53 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 064` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-001312.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001312.step2.totals.json`
  - **TC-001313** — BUYPASS ATL105 Visa Credit Balance Inquiry – Credential on File — TC-001313 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001313.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACT** — BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001291** — BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contact Chip — TC-001291 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001291.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-001292** — BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contact Chip — TC-001292 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001292.step1.balance-inquiry.json` — 5 segments, 56 elements (21 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 042` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-001292.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001292.step2.totals.json`
  - **TC-001293** — BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contact Chip — TC-001293 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001293.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-001294** — BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contact Chip — TC-001294 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001294.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACTLESS** — BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001295** — BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contactless Chip — TC-001295 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001295.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-001296** — BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contactless Chip — TC-001296 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001296.step1.balance-inquiry.json` — 5 segments, 56 elements (21 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 042` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-001296.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001296.step2.totals.json`
  - **TC-001297** — BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contactless Chip — TC-001297 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001297.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-001298** — BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contactless Chip — TC-001298 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001298.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-001413** — BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contactless Chip — TC-001413 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001413.json` — 4 segments, 31 elements (10 provisional, 0 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 066` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Balance Inquiry – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_FALLBACK** — BUYPASS ATL105 Visa Credit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001308** — BUYPASS ATL105 Visa Credit Balance Inquiry – Chip Fallback — TC-001308 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001308.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-001309** — BUYPASS ATL105 Visa Credit Balance Inquiry – Chip Fallback — TC-001309 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001309.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-001309.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001309.step2.totals.json`
  - **TC-001310** — BUYPASS ATL105 Visa Credit Balance Inquiry – Chip Fallback — TC-001310 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001310.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Visa Credit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Visa Credit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Visa Credit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Balance Inquiry – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 Visa Credit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001299** — BUYPASS ATL105 Visa Credit Balance Inquiry – Magnetic Stripe — TC-001299 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001299.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-001300** — BUYPASS ATL105 Visa Credit Balance Inquiry – Magnetic Stripe — TC-001300 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001300.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-001300.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001300.step2.totals.json`
  - **TC-001301** — BUYPASS ATL105 Visa Credit Balance Inquiry – Magnetic Stripe — TC-001301 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001301.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Visa Credit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Visa Credit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Visa Credit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MANUAL** — BUYPASS ATL105 Visa Credit Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001305** — BUYPASS ATL105 Visa Credit Balance Inquiry – Manual / Keyed — TC-001305 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001305.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-001306** — BUYPASS ATL105 Visa Credit Balance Inquiry – Manual / Keyed — TC-001306 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001306.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-001306.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001306.step2.totals.json`
  - **TC-001307** — BUYPASS ATL105 Visa Credit Balance Inquiry – Manual / Keyed — TC-001307 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001307.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E020` (spec_derived, pNone); `100.SegmentLength = 107` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MANUAL@MCC_6051** — BUYPASS ATL105 Visa Credit Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MANUAL@MCC_6211** — BUYPASS ATL105 Visa Credit Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Visa Credit Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-BALANCE_INQUIRY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Balance Inquiry – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-CREDENTIAL_ON_FILE** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001238** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Credential on File — TC-001238 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001238.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001239** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Credential on File — TC-001239 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001239.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001240** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Credential on File — TC-001240 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001240.step1.moto-auth-only.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001240.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001240.step2.cancellation.json`
  - **TC-001241** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Credential on File — TC-001241 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001241.step1.moto-auth-only.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001241.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-001241.step2.completion.json`
  - **TC-001242** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Credential on File — TC-001242 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001242.step1.moto-auth-only.json` — 3 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001242.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001242.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-001242.step3.cancellation.json`
  - **TC-001243** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Credential on File — TC-001243 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001243.step1.moto-auth-only.json` — 4 segments, 86 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001243.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001243.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001243.step3.totals.json`
  - **TC-001244** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Credential on File — TC-001244 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001244.step1.moto-auth-only.json` — 4 segments, 89 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001244.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-001244.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001244.step3.totals.json`
  - **TC-001245** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Credential on File — TC-001245 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001245.step1.moto-auth-only.json` — 4 segments, 53 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001245.step1.moto-auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001245.step2.totals.json`
  - **TC-001246** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Credential on File — TC-001246 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001246.step1.moto-auth-only.json` — 3 segments, 72 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001246.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-001246.step2.completion.json`
  - **TC-001247** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Credential on File — TC-001247 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001247.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001248** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Credential on File — TC-001248 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001248.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-MOTO_AUTH_ONLY-MANUAL** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001221** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001221 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001221.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001222** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001222 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001222.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001223** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001223 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001223.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001223.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001223.step2.cancellation.json`
  - **TC-001224** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001224 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001224.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001224.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-001224.step2.completion.json`
  - **TC-001225** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001225 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001225.step1.moto-auth-only.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001225.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001225.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-001225.step3.cancellation.json`
  - **TC-001226** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001226 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001226.step1.moto-auth-only.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001226.step1.moto-auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-001226.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001226.step3.totals.json`
  - **TC-001227** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001227 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001227.step1.moto-auth-only.json` — 4 segments, 71 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001227.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-001227.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001227.step3.totals.json`
  - **TC-001228** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001228 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001228.step1.moto-auth-only.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001228.step1.moto-auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001228.step2.totals.json`
  - **TC-001229** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001229 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001229.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-001229.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-001229.step2.completion.json`
  - **TC-001230** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001230 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001230.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001231** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001231 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001231.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001232** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001232 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001232.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001233** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001233 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001233.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001234** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001234 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001234.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001235** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001235 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001235.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001236** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001236 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001236.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001237** — BUYPASS ATL105 Visa Credit Mail/Phone Authorization Only – Manual / Keyed — TC-001237 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001237.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-MOTO_PURCHASE-CREDENTIAL_ON_FILE** — BUYPASS ATL105 Visa Credit Mail/Phone Purchase – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001061** — BUYPASS ATL105 Visa Credit Mail/Phone Purchase – Credential on File — TC-001061 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001061.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001062** — BUYPASS ATL105 Visa Credit Mail/Phone Purchase – Credential on File — TC-001062 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001062.step1.moto-purchase.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001062.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-001062.step2.moto-reversal.json`
  - **TC-001063** — BUYPASS ATL105 Visa Credit Mail/Phone Purchase – Credential on File — TC-001063 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001063.step1.moto-purchase.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001063.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001063.step2.timeout-reversal.json`
  - **TC-001064** — BUYPASS ATL105 Visa Credit Mail/Phone Purchase – Credential on File — TC-001064 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001064.step1.moto-purchase.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001064.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001064.step2.timeout-reversal.json`
  - **TC-001065** — BUYPASS ATL105 Visa Credit Mail/Phone Purchase – Credential on File — TC-001065 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001065.step1.moto-purchase.json` — 3 segments, 108 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001065.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001065.step2.timeout-reversal.json`
    - Step 3 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001065.step3.moto-purchase.json`
  - **TC-001066** — BUYPASS ATL105 Visa Credit Mail/Phone Purchase – Credential on File — TC-001066 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001066.step1.moto-purchase.json` — 4 segments, 86 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001066.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-001066.step2.moto-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001066.step3.totals.json`
  - **TC-001067** — BUYPASS ATL105 Visa Credit Mail/Phone Purchase – Credential on File — TC-001067 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001067.step1.moto-purchase.json` — 4 segments, 86 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001067.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001067.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001067.step3.totals.json`
  - **TC-001068** — BUYPASS ATL105 Visa Credit Mail/Phone Purchase – Credential on File — TC-001068 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001068.step1.moto-purchase.json` — 4 segments, 53 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001068.step1.moto-purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001068.step2.totals.json`
  - **TC-001069** — BUYPASS ATL105 Visa Credit Mail/Phone Purchase – Credential on File — TC-001069 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001069.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001070** — BUYPASS ATL105 Visa Credit Mail/Phone Purchase – Credential on File — TC-001070 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001070.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-MOTO_PURCHASE-MANUAL** — BUYPASS ATL105 Visa Credit Mail/Phone Purchase – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001051** — BUYPASS ATL105 Visa Credit Mail/Phone Purchase – Manual / Keyed — TC-001051 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001051.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001052** — BUYPASS ATL105 Visa Credit Mail/Phone Purchase – Manual / Keyed — TC-001052 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001052.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001052.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-001052.step2.moto-reversal.json`
  - **TC-001053** — BUYPASS ATL105 Visa Credit Mail/Phone Purchase – Manual / Keyed — TC-001053 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001053.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001053.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001053.step2.timeout-reversal.json`
  - **TC-001054** — BUYPASS ATL105 Visa Credit Mail/Phone Purchase – Manual / Keyed — TC-001054 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001054.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001054.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001054.step2.timeout-reversal.json`
  - **TC-001055** — BUYPASS ATL105 Visa Credit Mail/Phone Purchase – Manual / Keyed — TC-001055 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001055.step1.moto-purchase.json` — 3 segments, 81 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001055.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001055.step2.timeout-reversal.json`
    - Step 3 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001055.step3.moto-purchase.json`
  - **TC-001056** — BUYPASS ATL105 Visa Credit Mail/Phone Purchase – Manual / Keyed — TC-001056 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001056.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001056.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-001056.step2.moto-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001056.step3.totals.json`
  - **TC-001057** — BUYPASS ATL105 Visa Credit Mail/Phone Purchase – Manual / Keyed — TC-001057 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001057.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001057.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001057.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001057.step3.totals.json`
  - **TC-001058** — BUYPASS ATL105 Visa Credit Mail/Phone Purchase – Manual / Keyed — TC-001058 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001058.step1.moto-purchase.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-001058.step1.moto-purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001058.step2.totals.json`
  - **TC-001059** — BUYPASS ATL105 Visa Credit Mail/Phone Purchase – Manual / Keyed — TC-001059 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001059.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001060** — BUYPASS ATL105 Visa Credit Mail/Phone Purchase – Manual / Keyed — TC-001060 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001060.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000821** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000821 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000821.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000823** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000823 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000823.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000824** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000824 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000824.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000825** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000825 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000825.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000826** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000826 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000826.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000827** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000827 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000827.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000829** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000829 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000829.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000830** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000830 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000830.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000831** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000831 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000831.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000832** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000832 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000832.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000838** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000838 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000838.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000839** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000839 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000839.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000840** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000840 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000840.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000841** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000841 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-000841.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000842** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000842 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-000842.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000843** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000843 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000843.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000844** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000844 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000844.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000845** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000845 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000845.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 138` (spec_derived, pNone)
  - **TC-000846** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000846 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000846.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000846.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000846.step2.reversal.json`
  - **TC-000847** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000847 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000847.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000847.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000847.step2.timeout-reversal.json`
  - **TC-000848** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000848 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000848.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000848.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-000848.step2.void.json`
  - **TC-000849** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000849 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000849.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000849.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000849.step2.timeout-reversal.json`
  - **TC-000850** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000850 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000850.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000850.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-000850.step2.split-tender.json`
  - **TC-000851** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000851 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000851.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000851.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000851.step2.timeout-reversal.json`
  - **TC-000852** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000852 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000852.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000852.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000852.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000852.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000852.step4.timeout-reversal.json`
  - **TC-000853** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000853 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000853.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000853.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000853.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000853.step3.totals.json`
  - **TC-000854** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000854 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000854.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000854.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000854.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000854.step3.totals.json`
  - **TC-000855** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000855 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000855.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000855.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000855.step2.totals.json`
  - **TC-000857** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000857 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000857.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000858** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000858 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000858.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000859** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000859 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000859.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000860** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000860 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000860.json` — 3 segments, 30 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000861** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000861 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000861.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000863** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-000863 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000863.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5552** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001338** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001338 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001338.json` — 4 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-001340** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001340 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-001340 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-001341** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001341 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-001341 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-001342** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001342 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001342.step1.purchase.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001342.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001342.step2.timeout-reversal.json`
  - **TC-001344** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe — TC-001344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001344.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-UNATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001005** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001005 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001005.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001007** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001007 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001007.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001008** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001008 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001008.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001009** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001009 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001009.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001010** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001010 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001010.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001011** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001011 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001011.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001013** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001013 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001013.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001014** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001014 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001014.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001015** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001015 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001015.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001016** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001016 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001016.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001022** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001022 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001022.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001023** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001023 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001023.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001024** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001024 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001024.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001025** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001025 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-001025.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001026** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001026 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-001026.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001027** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001027 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-001027 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-001028** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001028 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001028.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001029** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001029 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001029.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001030** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001030 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001030.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001031** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001031 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001031.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001031.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-001031.step2.reversal.json`
  - **TC-001032** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001032 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001032.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001032.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001032.step2.timeout-reversal.json`
  - **TC-001033** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001033 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001033.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001033.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-001033.step2.void.json`
  - **TC-001034** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001034 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001034.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001034.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001034.step2.timeout-reversal.json`
  - **TC-001035** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001035 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001035.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001035.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-001035.step2.split-tender.json`
  - **TC-001036** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001036 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001036.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001036.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001036.step2.timeout-reversal.json`
  - **TC-001037** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001037 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001037.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001037.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001037.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001037.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001037.step4.timeout-reversal.json`
  - **TC-001038** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001038 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001038.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001038.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-001038.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001038.step3.totals.json`
  - **TC-001039** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001039 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001039.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001039.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001039.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001039.step3.totals.json`
  - **TC-001040** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001040 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001040.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001040.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001040.step2.totals.json`
  - **TC-001042** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001042 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001042.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001043** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001043 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001043.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001044** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001044 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001044.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001045** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001045 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001045.json` — 3 segments, 30 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001046** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001046 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001046.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001048** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001048 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001048.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@MCC_5542** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@MCC_5552** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001345** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001345 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001345.json` — 4 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-001347** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001347 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-001347 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-001348** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001348 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-001348 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-001349** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001349 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001349.step1.purchase.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001349.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001349.step2.timeout-reversal.json`
  - **TC-001351** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device — TC-001351 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001351.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-UNATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-CREDENTIAL_ON_FILE** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000956** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000956 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000956.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000958** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000958 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000958.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000959** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000959 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000959.json` — 3 segments, 39 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000960** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000960 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000960.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000961** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000961 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000961.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000962** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000962 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000962.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000964** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000964 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000964.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000965** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000965 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000965.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000966** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000966 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000966.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000967** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000967 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000967.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000973** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000973 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000973.json` — 3 segments, 39 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000974** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000974 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000974.json` — 3 segments, 39 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000975** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000975 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000975.json` — 3 segments, 39 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000976** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000976 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000976.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000977** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000977 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000977.json` — 3 segments, 39 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000978** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000978 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000978.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000979** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000979 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000979.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000980** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000980 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-000980.json` — 3 segments, 38 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000981** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000981 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-000981.json` — 3 segments, 38 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000982** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000982 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000982.json` — 3 segments, 39 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000983** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000983 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000983.json` — 3 segments, 39 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000984** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000984 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000984.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000985** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000985 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000985.step1.purchase.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000985.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000985.step2.reversal.json`
  - **TC-000986** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000986 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000986.step1.purchase.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000986.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000986.step2.timeout-reversal.json`
  - **TC-000987** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000987 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000987.step1.purchase.json` — 3 segments, 72 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000987.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-000987.step2.void.json`
  - **TC-000988** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000988 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000988.step1.purchase.json` — 3 segments, 72 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000988.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000988.step2.timeout-reversal.json`
  - **TC-000989** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000989 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000989.step1.purchase.json` — 3 segments, 71 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000989.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-000989.step2.split-tender.json`
  - **TC-000990** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000990 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000990.step1.purchase.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000990.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000990.step2.timeout-reversal.json`
  - **TC-000991** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000991 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000991.step1.purchase.json` — 3 segments, 144 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000991.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000991.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000991.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000991.step4.timeout-reversal.json`
  - **TC-000992** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000992 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000992.step1.purchase.json` — 4 segments, 86 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000992.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000992.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000992.step3.totals.json`
  - **TC-000993** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000993 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000993.step1.purchase.json` — 4 segments, 86 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000993.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000993.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000993.step3.totals.json`
  - **TC-000994** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000994 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000994.step1.purchase.json` — 4 segments, 53 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000994.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000994.step2.totals.json`
  - **TC-000996** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000996 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000996.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000997** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000997 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000997.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000998** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000998 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000998.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000999** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-000999 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000999.json` — 3 segments, 39 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001000** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-001000 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001000.json` — 3 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001002** — BUYPASS ATL105 Visa Credit Purchase/Capture – Credential on File — TC-001002 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001002.json` — 3 segments, 39 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000666** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000666 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000666.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000667** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000667 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000667.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000668** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000668 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000668.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000669** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000669 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000669.json` — 4 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000670** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000670 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000670.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000671** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000671 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000671.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000672** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000672 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000672.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000673** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000673 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000673.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000674** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000674 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000674.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000675** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000675 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000675.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000676** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000676 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000676.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000677** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000677 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000677.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000678** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000678 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000678.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000679** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000679 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000679.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000680** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000680 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000680.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000681** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000681.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000682** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000682 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000682.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000683** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000683 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000683.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000684** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000684 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000684.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000685** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000685 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000685.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000686** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000686 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-000686.json` — 4 segments, 41 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000687** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000687 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-000687.json` — 4 segments, 41 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000688** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000688 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000688.json` — 4 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000689** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000689 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000689.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000690** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000690 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000690.json` — 4 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000691** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000691 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000691.json` — 4 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000692** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000692 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000692.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000693** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000693 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000693.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000693.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000693.step2.reversal.json`
  - **TC-000694** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000694 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000694.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000694.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000694.step2.timeout-reversal.json`
  - **TC-000695** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000695 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000695.step1.purchase.json` — 4 segments, 66 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000695.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-000695.step2.void.json`
  - **TC-000696** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000696 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000696.step1.purchase.json` — 4 segments, 66 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000696.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000696.step2.timeout-reversal.json`
  - **TC-000697** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000697 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000697.step1.purchase.json` — 4 segments, 77 elements (24 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000697.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-000697.step2.split-tender.json`
  - **TC-000698** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000698 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000698.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000698.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000698.step2.timeout-reversal.json`
  - **TC-000699** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000699 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000699.step1.purchase.json` — 4 segments, 120 elements (39 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000699.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000699.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000699.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000699.step4.timeout-reversal.json`
  - **TC-000700** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000700 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000700.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000700.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000700.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000700.step3.totals.json`
  - **TC-000701** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000701 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000701.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000701.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000701.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000701.step3.totals.json`
  - **TC-000702** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000702 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000702.step1.purchase.json` — 5 segments, 56 elements (17 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000702.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000702.step2.totals.json`
  - **TC-000703** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000703 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000703.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000704** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000704 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000704.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000705** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000705 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000705.json` — 4 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000706** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000706 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000706.json` — 4 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000707** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000707 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000707.json` — 4 segments, 42 elements (15 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000708** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000708 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000708.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000709** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000709 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000709.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000710** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000710 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000710.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000711** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000711 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-000711.json` — 4 segments, 41 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000712** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-000712 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-000712.json` — 4 segments, 41 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001414** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-001414 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001414.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@MCC_5542** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001406** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-001406 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001406.json` — 5 segments, 51 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@MCC_5552** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001317** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-001317 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001317.json` — 5 segments, 48 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-001318** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-001318 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001318.json` — 5 segments, 48 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-001319** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-001319 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-001319 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-001320** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-001320 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-001320 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-001321** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-001321 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001321.step1.purchase.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001321.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001321.step2.timeout-reversal.json`
  - **TC-001322** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-001322 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001322.json` — 5 segments, 48 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-001323** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip — TC-001323 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001323.json` — 5 segments, 51 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACT@UTILITIES-UNATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000713** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000713 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000713.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000714** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000714 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000714.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000715** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000715 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000715.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000716** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000716 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000716.json` — 4 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000717** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000717 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000717.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000718** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000718 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000718.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000719** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000719 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000719.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000720** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000720 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000720.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000721** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000721 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000721.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000722** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000722 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000722.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000723** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000723 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000723.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000724** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000724 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000724.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000725** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000725 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000725.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000726** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000726 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000726.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000727** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000727 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000727.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000728** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000728 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000728.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000729** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000729 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000729.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000730** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000730 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000730.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000731** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000731 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000731.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000732** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000732 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000732.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000733** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000733 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-000733.json` — 4 segments, 41 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000734** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000734 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-000734.json` — 4 segments, 41 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000735** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000735 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000735.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000736** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000736 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000736.json` — 4 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000737** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000737 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000737.json` — 4 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000738** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000738 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000738.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000739** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000739 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000739.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000739.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000739.step2.reversal.json`
  - **TC-000740** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000740 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000740.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000740.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000740.step2.timeout-reversal.json`
  - **TC-000741** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000741 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000741.step1.purchase.json` — 4 segments, 66 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000741.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-000741.step2.void.json`
  - **TC-000742** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000742 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000742.step1.purchase.json` — 4 segments, 66 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000742.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000742.step2.timeout-reversal.json`
  - **TC-000743** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000743 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000743.step1.purchase.json` — 4 segments, 77 elements (24 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000743.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-000743.step2.split-tender.json`
  - **TC-000744** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000744 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000744.step1.purchase.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000744.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000744.step2.timeout-reversal.json`
  - **TC-000745** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000745 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000745.step1.purchase.json` — 4 segments, 120 elements (39 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000745.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000745.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000745.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000745.step4.timeout-reversal.json`
  - **TC-000746** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000746 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000746.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000746.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000746.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000746.step3.totals.json`
  - **TC-000747** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000747 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000747.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000747.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000747.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000747.step3.totals.json`
  - **TC-000748** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000748 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000748.step1.purchase.json` — 5 segments, 56 elements (17 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000748.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000748.step2.totals.json`
  - **TC-000749** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000749 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000749.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000750** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000750 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000750.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000751** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000751 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000751.json` — 4 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000752** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000752 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000752.json` — 4 segments, 42 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000753** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000753 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000753.json` — 4 segments, 42 elements (15 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000754** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000754 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000754.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000755** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000755 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000755.json` — 4 segments, 42 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000756** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000756 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000756.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000757** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000757 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-000757.json` — 4 segments, 41 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000758** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-000758 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-000758.json` — 4 segments, 41 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001411** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-001411 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001411.json` — 4 segments, 32 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = ` (deliberate_violation, pNone); `100.SegmentLength = 123` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@MCC_5542** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001407** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-001407 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001407.json` — 5 segments, 51 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@MCC_5552** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001324** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-001324 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001324.json` — 5 segments, 48 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-001325** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-001325 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001325.json` — 5 segments, 48 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-001326** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-001326 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-001326 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-001327** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-001327 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-001327 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-001328** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-001328 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001328.step1.purchase.json` — 5 segments, 84 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001328.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001328.step2.timeout-reversal.json`
  - **TC-001329** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-001329 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001329.json` — 5 segments, 48 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-001330** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip — TC-001330 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001330.json` — 5 segments, 51 elements (16 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_CONTACTLESS@UTILITIES-UNATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000911** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000911 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000911.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000913** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000913 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000913.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000914** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000914 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000914.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000915** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000915 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000915.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000916** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000916 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000916.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000917** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000917 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000917.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000919** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000919 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000919.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000920** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000920 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000920.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000921** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000921 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000921.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000922** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000922 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000922.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000928** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000928 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000928.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000929** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000929 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000929.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000930** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000930 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000930.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000931** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000931 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-000931.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000932** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000932 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-000932.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000933** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000933 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000933.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000934** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000934 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000934.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000935** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000935 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000935.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000936** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000936 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000936.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000936.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000936.step2.reversal.json`
  - **TC-000937** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000937 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000937.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000937.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000937.step2.timeout-reversal.json`
  - **TC-000938** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000938 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000938.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000938.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-000938.step2.void.json`
  - **TC-000939** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000939 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000939.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000939.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000939.step2.timeout-reversal.json`
  - **TC-000940** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000940 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000940.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000940.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-000940.step2.split-tender.json`
  - **TC-000941** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000941 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000941.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000941.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000941.step2.timeout-reversal.json`
  - **TC-000942** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000942 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000942.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000942.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000942.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000942.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000942.step4.timeout-reversal.json`
  - **TC-000943** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000943 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000943.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000943.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000943.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000943.step3.totals.json`
  - **TC-000944** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000944 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000944.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000944.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000944.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000944.step3.totals.json`
  - **TC-000945** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000945 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000945.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000945.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000945.step2.totals.json`
  - **TC-000947** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000947 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000947.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000948** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000948 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000948.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000949** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000949 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000949.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000950** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000950 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000950.json` — 3 segments, 30 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000951** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000951 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000951.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000953** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-000953 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000953.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001410** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback — TC-001410 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001410.json` — 3 segments, 19 elements (7 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 076` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK@MCC_5552** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000759** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000759 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000759.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000761** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000761 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000761.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000762** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000762 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000762.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000763** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000763 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000763.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000764** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000764 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000764.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000765** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000765 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000765.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000767** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000767 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000767.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000768** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000768 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000768.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000769** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000769 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000769.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000770** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000770 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000770.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000776** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000776 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000776.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000777** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000777 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000777.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000778** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000778 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000778.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000779** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000779 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000779.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000780** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000780 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-000780.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000781** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000781 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-000781.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000782** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000782 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000782.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000783** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000783 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000783.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000784** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000784 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000784.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000785** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000785 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000785.json` — 3 segments, 27 elements (9 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000786** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000786 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000786.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 138` (spec_derived, pNone)
  - **TC-000787** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000787 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000787.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000787.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000787.step2.reversal.json`
  - **TC-000788** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000788 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000788.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000788.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000788.step2.timeout-reversal.json`
  - **TC-000789** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000789 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000789.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000789.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-000789.step2.void.json`
  - **TC-000790** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000790 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000790.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000790.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000790.step2.timeout-reversal.json`
  - **TC-000791** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000791 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000791.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000791.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-000791.step2.split-tender.json`
  - **TC-000792** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000792 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000792.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000792.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000792.step2.timeout-reversal.json`
  - **TC-000793** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000793 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000793.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000793.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000793.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000793.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000793.step4.timeout-reversal.json`
  - **TC-000794** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000794 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000794.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000794.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000794.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000794.step3.totals.json`
  - **TC-000795** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000795 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000795.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000795.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000795.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000795.step3.totals.json`
  - **TC-000796** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000796 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000796.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000796.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000796.step2.totals.json`
  - **TC-000798** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000798 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000798.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000799** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000799 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000799.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000800** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000800 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000800.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000801** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000801 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000801.json` — 3 segments, 30 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000802** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000802 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000802.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000804** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000804 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000804.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000807** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000807 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000807.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000814** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000814 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000814.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-000820** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-000820 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000820.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@MCC_5552** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001331** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-001331 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001331.json` — 4 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-001333** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-001333 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-001333 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-001334** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-001334 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-001334 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-001335** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-001335 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001335.step1.purchase.json` — 4 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-001335.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-001335.step2.timeout-reversal.json`
  - **TC-001337** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe — TC-001337 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001337.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4020` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-MAGSTRIPE@UTILITIES-UNATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-000866** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000866 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000866.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000868** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000868 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000868.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000869** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000869 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000869.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000870** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000870 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000870.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000871** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000871 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000871.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000872** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000872 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000872.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000874** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000874 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000874.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000875** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000875 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000875.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000876** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000876 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000876.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000877** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000877 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000877.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000883** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000883 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000883.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000884** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000884 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000884.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000885** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000885 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000885.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000886** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000886 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-000886.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000887** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000887 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-000887.json` — 3 segments, 29 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000888** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000888 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000888.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000889** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000889 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000889.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000890** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000890 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000890.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000891** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000891 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000891.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000891.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000891.step2.reversal.json`
  - **TC-000892** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000892 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000892.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000892.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000892.step2.timeout-reversal.json`
  - **TC-000893** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000893 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000893.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000893.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-000893.step2.void.json`
  - **TC-000894** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000894 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000894.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000894.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000894.step2.timeout-reversal.json`
  - **TC-000895** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000895 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000895.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000895.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-000895.step2.split-tender.json`
  - **TC-000896** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000896 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000896.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000896.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000896.step2.timeout-reversal.json`
  - **TC-000897** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000897 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000897.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000897.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000897.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000897.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000897.step4.timeout-reversal.json`
  - **TC-000898** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000898 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000898.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000898.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-000898.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000898.step3.totals.json`
  - **TC-000899** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000899 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000899.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000899.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-000899.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-000899.step3.totals.json`
  - **TC-000900** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000900 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000900.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-000900.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-000900.step2.totals.json`
  - **TC-000902** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000902 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000902.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000903** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000903 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000903.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000904** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000904 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000904.json` — 3 segments, 30 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000905** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000905 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000905.json` — 3 segments, 30 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000906** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000906 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000906.json` — 3 segments, 30 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-000908** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed — TC-000908 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-000908.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL@MCC_5552** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001266** — BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Magnetic Stripe — TC-001266 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001266.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001267** — BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Magnetic Stripe — TC-001267 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001267.step1.return.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001267.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001267.step2.void-return.json`
  - **TC-001268** — BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Magnetic Stripe — TC-001268 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001268.step1.return.json` — 4 segments, 71 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001268.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001268.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001268.step3.totals.json`
  - **TC-001269** — BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Magnetic Stripe — TC-001269 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001269.step1.return.json` — 4 segments, 44 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001269.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001269.step2.totals.json`
  - **TC-001270** — BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Magnetic Stripe — TC-001270 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001270.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001286** — BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Mobile Commerce Device — TC-001286 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001286.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001287** — BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Mobile Commerce Device — TC-001287 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001287.step1.return.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001287.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001287.step2.void-return.json`
  - **TC-001288** — BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Mobile Commerce Device — TC-001288 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001288.step1.return.json` — 4 segments, 71 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001288.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001288.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001288.step3.totals.json`
  - **TC-001289** — BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Mobile Commerce Device — TC-001289 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001289.step1.return.json` — 4 segments, 44 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001289.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001289.step2.totals.json`
  - **TC-001290** — BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Mobile Commerce Device — TC-001290 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001290.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-CREDENTIAL_ON_FILE** — BUYPASS ATL105 Visa Credit Merchandise Return – Credential on File (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001281** — BUYPASS ATL105 Visa Credit Merchandise Return – Credential on File — TC-001281 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001281.json` — 3 segments, 36 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001282** — BUYPASS ATL105 Visa Credit Merchandise Return – Credential on File — TC-001282 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001282.step1.return.json` — 3 segments, 72 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001282.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001282.step2.void-return.json`
  - **TC-001283** — BUYPASS ATL105 Visa Credit Merchandise Return – Credential on File — TC-001283 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001283.step1.return.json` — 4 segments, 89 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001283.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001283.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001283.step3.totals.json`
  - **TC-001284** — BUYPASS ATL105 Visa Credit Merchandise Return – Credential on File — TC-001284 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001284.step1.return.json` — 4 segments, 53 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001284.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001284.step2.totals.json`
  - **TC-001285** — BUYPASS ATL105 Visa Credit Merchandise Return – Credential on File — TC-001285 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001285.json` — 3 segments, 36 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACT** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001249** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contact Chip — TC-001249 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001249.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001250** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contact Chip — TC-001250 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001250.step1.return.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001250.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001250.step2.void-return.json`
  - **TC-001251** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contact Chip — TC-001251 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001251.step1.return.json` — 5 segments, 83 elements (30 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001251.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001251.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001251.step3.totals.json`
  - **TC-001252** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contact Chip — TC-001252 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001252.step1.return.json` — 5 segments, 56 elements (21 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001252.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001252.step2.totals.json`
  - **TC-001253** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contact Chip — TC-001253 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001253.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001254** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contact Chip — TC-001254 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001254.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001412** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contact Chip — TC-001412 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001412.json` — 4 segments, 32 elements (10 provisional, 0 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 083` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001255** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contactless Chip — TC-001255 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001255.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001256** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contactless Chip — TC-001256 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001256.step1.return.json` — 4 segments, 66 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001256.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001256.step2.void-return.json`
  - **TC-001257** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contactless Chip — TC-001257 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001257.step1.return.json` — 5 segments, 83 elements (30 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001257.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001257.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001257.step3.totals.json`
  - **TC-001258** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contactless Chip — TC-001258 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001258.step1.return.json` — 5 segments, 56 elements (21 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001258.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001258.step2.totals.json`
  - **TC-001259** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contactless Chip — TC-001259 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001259.json` — 4 segments, 39 elements (13 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001260** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contactless Chip — TC-001260 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001260.json` — 4 segments, 39 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001409** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contactless Chip — TC-001409 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001409.json` — 4 segments, 32 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.AccountNumber = ` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-EMV_FALLBACK** — BUYPASS ATL105 Visa Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001276** — BUYPASS ATL105 Visa Credit Merchandise Return – Chip Fallback — TC-001276 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001276.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001277** — BUYPASS ATL105 Visa Credit Merchandise Return – Chip Fallback — TC-001277 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001277.step1.return.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001277.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001277.step2.void-return.json`
  - **TC-001278** — BUYPASS ATL105 Visa Credit Merchandise Return – Chip Fallback — TC-001278 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001278.step1.return.json` — 4 segments, 71 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001278.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001278.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001278.step3.totals.json`
  - **TC-001279** — BUYPASS ATL105 Visa Credit Merchandise Return – Chip Fallback — TC-001279 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001279.step1.return.json` — 4 segments, 44 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001279.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001279.step2.totals.json`
  - **TC-001280** — BUYPASS ATL105 Visa Credit Merchandise Return – Chip Fallback — TC-001280 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001280.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Visa Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Visa Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Visa Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Visa Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-MAGSTRIPE** — BUYPASS ATL105 Visa Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001261** — BUYPASS ATL105 Visa Credit Merchandise Return – Magnetic Stripe — TC-001261 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001261.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
  - **TC-001262** — BUYPASS ATL105 Visa Credit Merchandise Return – Magnetic Stripe — TC-001262 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001262.step1.return.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001262.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001262.step2.void-return.json`
  - **TC-001263** — BUYPASS ATL105 Visa Credit Merchandise Return – Magnetic Stripe — TC-001263 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001263.step1.return.json` — 4 segments, 71 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001263.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001263.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001263.step3.totals.json`
  - **TC-001264** — BUYPASS ATL105 Visa Credit Merchandise Return – Magnetic Stripe — TC-001264 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001264.step1.return.json` — 4 segments, 44 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 121` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001264.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001264.step2.totals.json`
  - **TC-001265** — BUYPASS ATL105 Visa Credit Merchandise Return – Magnetic Stripe — TC-001265 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001265.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 121` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Visa Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Visa Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Visa Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Visa Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-MANUAL** — BUYPASS ATL105 Visa Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-001271** — BUYPASS ATL105 Visa Credit Merchandise Return – Manual / Keyed — TC-001271 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001271.json` — 3 segments, 27 elements (10 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-001272** — BUYPASS ATL105 Visa Credit Merchandise Return – Manual / Keyed — TC-001272 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001272.step1.return.json` — 3 segments, 54 elements (18 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001272.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001272.step2.void-return.json`
  - **TC-001273** — BUYPASS ATL105 Visa Credit Merchandise Return – Manual / Keyed — TC-001273 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001273.step1.return.json` — 4 segments, 71 elements (27 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001273.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-001273.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-001273.step3.totals.json`
  - **TC-001274** — BUYPASS ATL105 Visa Credit Merchandise Return – Manual / Keyed — TC-001274 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001274.step1.return.json` — 4 segments, 44 elements (18 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-001274.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-001274.step2.totals.json`
  - **TC-001275** — BUYPASS ATL105 Visa Credit Merchandise Return – Manual / Keyed — TC-001275 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-001275.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7020` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-CREDIT-VISA-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Visa Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Visa Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Visa Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Visa Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CREDIT-VISA-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Visa Credit Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-001027`
- `TC-001319`
- `TC-001320`
- `TC-001326`
- `TC-001327`
- `TC-001333`
- `TC-001334`
- `TC-001340`
- `TC-001341`
- `TC-001347`
- `TC-001348`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
