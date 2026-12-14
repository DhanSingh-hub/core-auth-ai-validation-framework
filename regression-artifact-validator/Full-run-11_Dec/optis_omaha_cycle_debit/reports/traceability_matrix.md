# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-d4a05d5174` · Filter `full-atl105` · Selection `{"network": ["OPTIS_OMAHA_CYCLE"], "platform": ["BUYPASS"], "program": ["DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T15:32:06.056641+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T15:32:07.351328+00:00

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
| Total scenarios / test cases | 87 / 183 |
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
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024305 |  | PASS | test_data/TD-TC-024305.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024306 |  | PASS | test_data/TD-TC-024306.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024307 |  | PASS | test_data/TD-TC-024307.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024308 |  | PASS | test_data/TD-TC-024308.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024309 |  | PASS | step 1: test_data/TD-TC-024309.step1.auth-only.json; step 2: test_data/TD-TC-024309.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024310 |  | PASS | step 1: test_data/TD-TC-024310.step1.auth-only.json; step 2: test_data/TD-TC-024310.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024311 |  | PASS | step 1: test_data/TD-TC-024311.step1.auth-only.json; step 2: test_data/TD-TC-024311.step2.completion.json; step 3: test_data/TD-TC-024311.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024312 |  | PASS | step 1: test_data/TD-TC-024312.step1.auth-only.json; step 2: test_data/TD-TC-024312.step2.completion.json; step 3: test_data/TD-TC-024312.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024313 |  | PASS | step 1: test_data/TD-TC-024313.step1.auth-only.json; step 2: test_data/TD-TC-024313.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024314 |  | PASS | step 1: test_data/TD-TC-024314.step1.auth-only.json; step 2: test_data/TD-TC-024314.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024315 |  | PASS | step 1: test_data/TD-TC-024315.step1.auth-only.json; step 2: test_data/TD-TC-024315.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024316 |  | PASS | step 1: test_data/TD-TC-024316.step1.auth-only.json; step 2: test_data/TD-TC-024316.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024317 |  | PASS | step 1: test_data/TD-TC-024317.step1.auth-only.json; step 2: test_data/TD-TC-024317.step2.cancellation.json; step 3: test_data/TD-TC-024317.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024318 |  | PASS | step 1: test_data/TD-TC-024318.step1.auth-only.json; step 2: test_data/TD-TC-024318.step2.cancellation.json; step 3: test_data/TD-TC-024318.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024319 |  | PASS | step 1: test_data/TD-TC-024319.step1.auth-only.json; step 2: test_data/TD-TC-024319.step2.completion.json; step 3: test_data/TD-TC-024319.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024320 |  | PASS | step 1: test_data/TD-TC-024320.step1.auth-only.json; step 2: test_data/TD-TC-024320.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024321 |  | PASS | step 1: test_data/TD-TC-024321.step1.auth-only.json; step 2: test_data/TD-TC-024321.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024322 |  | PASS | test_data/TD-TC-024322.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024323 |  | PASS | test_data/TD-TC-024323.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024324 |  | PASS | test_data/TD-TC-024324.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024325 |  | PASS | test_data/TD-TC-024325.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024326 |  | PASS | test_data/TD-TC-024326.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024327 |  | PASS | step 1: test_data/TD-TC-024327.step1.auth-only.json; step 2: test_data/TD-TC-024327.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024328 |  | PASS | step 1: test_data/TD-TC-024328.step1.auth-only.json; step 2: test_data/TD-TC-024328.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024329 |  | PASS | step 1: test_data/TD-TC-024329.step1.auth-only.json; step 2: test_data/TD-TC-024329.step2.completion.json; step 3: test_data/TD-TC-024329.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024330 |  | PASS | step 1: test_data/TD-TC-024330.step1.auth-only.json; step 2: test_data/TD-TC-024330.step2.completion.json; step 3: test_data/TD-TC-024330.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024331 |  | PASS | step 1: test_data/TD-TC-024331.step1.auth-only.json; step 2: test_data/TD-TC-024331.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024332 |  | PASS | step 1: test_data/TD-TC-024332.step1.auth-only.json; step 2: test_data/TD-TC-024332.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024333 |  | PASS | step 1: test_data/TD-TC-024333.step1.auth-only.json; step 2: test_data/TD-TC-024333.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024334 |  | PASS | step 1: test_data/TD-TC-024334.step1.auth-only.json; step 2: test_data/TD-TC-024334.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024335 |  | PASS | step 1: test_data/TD-TC-024335.step1.auth-only.json; step 2: test_data/TD-TC-024335.step2.cancellation.json; step 3: test_data/TD-TC-024335.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024336 |  | PASS | step 1: test_data/TD-TC-024336.step1.auth-only.json; step 2: test_data/TD-TC-024336.step2.cancellation.json; step 3: test_data/TD-TC-024336.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024337 |  | PASS | step 1: test_data/TD-TC-024337.step1.auth-only.json; step 2: test_data/TD-TC-024337.step2.completion.json; step 3: test_data/TD-TC-024337.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024338 |  | PASS | step 1: test_data/TD-TC-024338.step1.auth-only.json; step 2: test_data/TD-TC-024338.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024339 |  | PASS | step 1: test_data/TD-TC-024339.step1.auth-only.json; step 2: test_data/TD-TC-024339.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024340 |  | PASS | test_data/TD-TC-024340.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024377 |  | PASS | test_data/TD-TC-024377.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024287 |  | PASS | test_data/TD-TC-024287.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024288 |  | PASS | test_data/TD-TC-024288.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024289 |  | PASS | test_data/TD-TC-024289.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024290 |  | PASS | test_data/TD-TC-024290.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024291 |  | PASS | step 1: test_data/TD-TC-024291.step1.auth-only.json; step 2: test_data/TD-TC-024291.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024292 |  | PASS | step 1: test_data/TD-TC-024292.step1.auth-only.json; step 2: test_data/TD-TC-024292.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024293 |  | PASS | step 1: test_data/TD-TC-024293.step1.auth-only.json; step 2: test_data/TD-TC-024293.step2.completion.json; step 3: test_data/TD-TC-024293.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024294 |  | PASS | step 1: test_data/TD-TC-024294.step1.auth-only.json; step 2: test_data/TD-TC-024294.step2.completion.json; step 3: test_data/TD-TC-024294.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024295 |  | PASS | step 1: test_data/TD-TC-024295.step1.auth-only.json; step 2: test_data/TD-TC-024295.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024296 |  | PASS | step 1: test_data/TD-TC-024296.step1.auth-only.json; step 2: test_data/TD-TC-024296.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024297 |  | PASS | step 1: test_data/TD-TC-024297.step1.auth-only.json; step 2: test_data/TD-TC-024297.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024298 |  | PASS | step 1: test_data/TD-TC-024298.step1.auth-only.json; step 2: test_data/TD-TC-024298.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024299 |  | PASS | step 1: test_data/TD-TC-024299.step1.auth-only.json; step 2: test_data/TD-TC-024299.step2.cancellation.json; step 3: test_data/TD-TC-024299.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024300 |  | PASS | step 1: test_data/TD-TC-024300.step1.auth-only.json; step 2: test_data/TD-TC-024300.step2.cancellation.json; step 3: test_data/TD-TC-024300.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024301 |  | PASS | step 1: test_data/TD-TC-024301.step1.auth-only.json; step 2: test_data/TD-TC-024301.step2.completion.json; step 3: test_data/TD-TC-024301.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024302 |  | PASS | step 1: test_data/TD-TC-024302.step1.auth-only.json; step 2: test_data/TD-TC-024302.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024303 |  | PASS | step 1: test_data/TD-TC-024303.step1.auth-only.json; step 2: test_data/TD-TC-024303.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024379 |  | PASS | test_data/TD-TC-024379.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024380 |  | PASS | test_data/TD-TC-024380.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024367 |  | PASS | test_data/TD-TC-024367.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024368 |  | PASS | test_data/TD-TC-024368.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024369 |  | PASS | test_data/TD-TC-024369.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024370 |  | PASS | step 1: test_data/TD-TC-024370.step1.balance-inquiry.json; step 2: test_data/TD-TC-024370.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024371 |  | PASS | test_data/TD-TC-024371.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-024372 |  | PASS | test_data/TD-TC-024372.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-024373 |  | PASS | test_data/TD-TC-024373.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-024374 |  | PASS | test_data/TD-TC-024374.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-024375 |  | PASS | step 1: test_data/TD-TC-024375.step1.balance-inquiry.json; step 2: test_data/TD-TC-024375.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-024376 |  | PASS | test_data/TD-TC-024376.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-024362 |  | PASS | test_data/TD-TC-024362.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-024363 |  | PASS | test_data/TD-TC-024363.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-024364 |  | PASS | test_data/TD-TC-024364.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-024365 |  | PASS | step 1: test_data/TD-TC-024365.step1.balance-inquiry.json; step 2: test_data/TD-TC-024365.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024208 |  | PASS | test_data/TD-TC-024208.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024209 |  | PASS | test_data/TD-TC-024209.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024210 |  | PASS | test_data/TD-TC-024210.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024212 |  | PASS | test_data/TD-TC-024212.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024213 |  | PASS | test_data/TD-TC-024213.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024214 |  | PASS | test_data/TD-TC-024214.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024215 |  | PASS | test_data/TD-TC-024215.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024216 |  | PASS | test_data/TD-TC-024216.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024218 |  | PASS | test_data/TD-TC-024218.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024219 |  | PASS | test_data/TD-TC-024219.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024226 |  | PASS | test_data/TD-TC-024226.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024227 |  | PASS | test_data/TD-TC-024227.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024228 |  | PASS | test_data/TD-TC-024228.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024229 |  | PASS | test_data/TD-TC-024229.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024230 |  | PASS | step 1: test_data/TD-TC-024230.step1.purchase.json; step 2: test_data/TD-TC-024230.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024231 |  | PASS | step 1: test_data/TD-TC-024231.step1.purchase.json; step 2: test_data/TD-TC-024231.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024232 |  | PASS | step 1: test_data/TD-TC-024232.step1.purchase.json; step 2: test_data/TD-TC-024232.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024233 |  | PASS | step 1: test_data/TD-TC-024233.step1.purchase.json; step 2: test_data/TD-TC-024233.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024234 |  | PASS | step 1: test_data/TD-TC-024234.step1.purchase.json; step 2: test_data/TD-TC-024234.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024235 |  | PASS | step 1: test_data/TD-TC-024235.step1.purchase.json; step 2: test_data/TD-TC-024235.step2.timeout-reversal.json; step 3: test_data/TD-TC-024235.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024236 |  | PASS | step 1: test_data/TD-TC-024236.step1.purchase.json; step 2: test_data/TD-TC-024236.step2.timeout-reversal.json; step 3: test_data/TD-TC-024236.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024237 |  | PASS | step 1: test_data/TD-TC-024237.step1.purchase.json; step 2: test_data/TD-TC-024237.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024238 |  | PASS | step 1: test_data/TD-TC-024238.step1.purchase.json; step 2: test_data/TD-TC-024238.step2.timeout-reversal.json; step 3: test_data/TD-TC-024238.step3.timeout-reversal.json; step 4: test_data/TD-TC-024238.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024239 |  | PASS | step 1: test_data/TD-TC-024239.step1.purchase.json; step 2: test_data/TD-TC-024239.step2.reversal.json; step 3: test_data/TD-TC-024239.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024240 |  | PASS | step 1: test_data/TD-TC-024240.step1.purchase.json; step 2: test_data/TD-TC-024240.step2.timeout-reversal.json; step 3: test_data/TD-TC-024240.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024241 |  | PASS | step 1: test_data/TD-TC-024241.step1.purchase.json; step 2: test_data/TD-TC-024241.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024243 |  | PASS | test_data/TD-TC-024243.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024244 |  | PASS | test_data/TD-TC-024244.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024246 |  | PASS | test_data/TD-TC-024246.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024247 |  | PASS | test_data/TD-TC-024247.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024248 |  | PASS | test_data/TD-TC-024248.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024249 |  | PASS | test_data/TD-TC-024249.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024251 |  | PASS | test_data/TD-TC-024251.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024252 |  | PASS | test_data/TD-TC-024252.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024253 |  | PASS | test_data/TD-TC-024253.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024254 |  | PASS | test_data/TD-TC-024254.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024255 |  | PASS | test_data/TD-TC-024255.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024257 |  | PASS | test_data/TD-TC-024257.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024258 |  | PASS | test_data/TD-TC-024258.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024265 |  | PASS | test_data/TD-TC-024265.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024266 |  | PASS | test_data/TD-TC-024266.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024267 |  | PASS | test_data/TD-TC-024267.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024268 |  | PASS | test_data/TD-TC-024268.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024269 |  | PASS | test_data/TD-TC-024269.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024270 |  | PASS | step 1: test_data/TD-TC-024270.step1.purchase.json; step 2: test_data/TD-TC-024270.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024271 |  | PASS | step 1: test_data/TD-TC-024271.step1.purchase.json; step 2: test_data/TD-TC-024271.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024272 |  | PASS | step 1: test_data/TD-TC-024272.step1.purchase.json; step 2: test_data/TD-TC-024272.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024273 |  | PASS | step 1: test_data/TD-TC-024273.step1.purchase.json; step 2: test_data/TD-TC-024273.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024274 |  | PASS | step 1: test_data/TD-TC-024274.step1.purchase.json; step 2: test_data/TD-TC-024274.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024275 |  | PASS | step 1: test_data/TD-TC-024275.step1.purchase.json; step 2: test_data/TD-TC-024275.step2.timeout-reversal.json; step 3: test_data/TD-TC-024275.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024276 |  | PASS | step 1: test_data/TD-TC-024276.step1.purchase.json; step 2: test_data/TD-TC-024276.step2.timeout-reversal.json; step 3: test_data/TD-TC-024276.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024277 |  | PASS | step 1: test_data/TD-TC-024277.step1.purchase.json; step 2: test_data/TD-TC-024277.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024278 |  | PASS | step 1: test_data/TD-TC-024278.step1.purchase.json; step 2: test_data/TD-TC-024278.step2.timeout-reversal.json; step 3: test_data/TD-TC-024278.step3.timeout-reversal.json; step 4: test_data/TD-TC-024278.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024279 |  | PASS | step 1: test_data/TD-TC-024279.step1.purchase.json; step 2: test_data/TD-TC-024279.step2.reversal.json; step 3: test_data/TD-TC-024279.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024280 |  | PASS | step 1: test_data/TD-TC-024280.step1.purchase.json; step 2: test_data/TD-TC-024280.step2.timeout-reversal.json; step 3: test_data/TD-TC-024280.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024281 |  | PASS | step 1: test_data/TD-TC-024281.step1.purchase.json; step 2: test_data/TD-TC-024281.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024283 |  | PASS | test_data/TD-TC-024283.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024284 |  | PASS | test_data/TD-TC-024284.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-024286 |  | PASS | test_data/TD-TC-024286.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024163 |  | PASS | test_data/TD-TC-024163.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024164 |  | PASS | test_data/TD-TC-024164.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024165 |  | PASS | test_data/TD-TC-024165.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024167 |  | PASS | test_data/TD-TC-024167.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024168 |  | PASS | test_data/TD-TC-024168.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024169 |  | PASS | test_data/TD-TC-024169.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024170 |  | PASS | test_data/TD-TC-024170.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024171 |  | PASS | test_data/TD-TC-024171.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024173 |  | PASS | test_data/TD-TC-024173.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024174 |  | PASS | test_data/TD-TC-024174.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024181 |  | PASS | test_data/TD-TC-024181.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024182 |  | PASS | test_data/TD-TC-024182.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024183 |  | PASS | test_data/TD-TC-024183.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024184 |  | PASS | test_data/TD-TC-024184.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024185 |  | PASS | test_data/TD-TC-024185.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024186 |  | PASS | test_data/TD-TC-024186.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024187 |  | PASS | test_data/TD-TC-024187.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024188 |  | PASS | step 1: test_data/TD-TC-024188.step1.purchase.json; step 2: test_data/TD-TC-024188.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024189 |  | PASS | step 1: test_data/TD-TC-024189.step1.purchase.json; step 2: test_data/TD-TC-024189.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024190 |  | PASS | step 1: test_data/TD-TC-024190.step1.purchase.json; step 2: test_data/TD-TC-024190.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024191 |  | PASS | step 1: test_data/TD-TC-024191.step1.purchase.json; step 2: test_data/TD-TC-024191.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024192 |  | PASS | step 1: test_data/TD-TC-024192.step1.purchase.json; step 2: test_data/TD-TC-024192.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024193 |  | PASS | step 1: test_data/TD-TC-024193.step1.purchase.json; step 2: test_data/TD-TC-024193.step2.timeout-reversal.json; step 3: test_data/TD-TC-024193.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024194 |  | PASS | step 1: test_data/TD-TC-024194.step1.purchase.json; step 2: test_data/TD-TC-024194.step2.timeout-reversal.json; step 3: test_data/TD-TC-024194.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024195 |  | PASS | step 1: test_data/TD-TC-024195.step1.purchase.json; step 2: test_data/TD-TC-024195.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024196 |  | PASS | step 1: test_data/TD-TC-024196.step1.purchase.json; step 2: test_data/TD-TC-024196.step2.timeout-reversal.json; step 3: test_data/TD-TC-024196.step3.timeout-reversal.json; step 4: test_data/TD-TC-024196.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024197 |  | PASS | step 1: test_data/TD-TC-024197.step1.purchase.json; step 2: test_data/TD-TC-024197.step2.reversal.json; step 3: test_data/TD-TC-024197.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024198 |  | PASS | step 1: test_data/TD-TC-024198.step1.purchase.json; step 2: test_data/TD-TC-024198.step2.timeout-reversal.json; step 3: test_data/TD-TC-024198.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024199 |  | PASS | step 1: test_data/TD-TC-024199.step1.purchase.json; step 2: test_data/TD-TC-024199.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024202 |  | PASS | test_data/TD-TC-024202.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024204 |  | PASS | test_data/TD-TC-024204.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024205 |  | PASS | test_data/TD-TC-024205.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024206 |  | PASS | test_data/TD-TC-024206.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-024207 |  | PASS | test_data/TD-TC-024207.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024348 |  | PASS | test_data/TD-TC-024348.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024349 |  | PASS | test_data/TD-TC-024349.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024350 |  | PASS | test_data/TD-TC-024350.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024351 |  | PASS | step 1: test_data/TD-TC-024351.step1.return.json; step 2: test_data/TD-TC-024351.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024352 |  | PASS | step 1: test_data/TD-TC-024352.step1.return.json; step 2: test_data/TD-TC-024352.step2.void-return.json; step 3: test_data/TD-TC-024352.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024353 |  | PASS | step 1: test_data/TD-TC-024353.step1.return.json; step 2: test_data/TD-TC-024353.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024354 |  | PASS | test_data/TD-TC-024354.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-024355 |  | PASS | test_data/TD-TC-024355.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-024356 |  | PASS | test_data/TD-TC-024356.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-024357 |  | PASS | test_data/TD-TC-024357.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-024358 |  | PASS | step 1: test_data/TD-TC-024358.step1.return.json; step 2: test_data/TD-TC-024358.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-024359 |  | PASS | step 1: test_data/TD-TC-024359.step1.return.json; step 2: test_data/TD-TC-024359.step2.void-return.json; step 3: test_data/TD-TC-024359.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-024360 |  | PASS | step 1: test_data/TD-TC-024360.step1.return.json; step 2: test_data/TD-TC-024360.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-024361 |  | PASS | test_data/TD-TC-024361.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE | business_scenario | request | TC-024341 |  | PASS | test_data/TD-TC-024341.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE | business_scenario | request | TC-024342 |  | PASS | test_data/TD-TC-024342.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE | business_scenario | request | TC-024343 |  | PASS | test_data/TD-TC-024343.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE | business_scenario | request | TC-024344 |  | PASS | step 1: test_data/TD-TC-024344.step1.return.json; step 2: test_data/TD-TC-024344.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE | business_scenario | request | TC-024345 |  | PASS | step 1: test_data/TD-TC-024345.step1.return.json; step 2: test_data/TD-TC-024345.step2.void-return.json; step 3: test_data/TD-TC-024345.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE | business_scenario | request | TC-024346 |  | PASS | step 1: test_data/TD-TC-024346.step1.return.json; step 2: test_data/TD-TC-024346.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-24E9E962 | BUYPASS ATL105 Optis (Omaha) Cycle Debit | TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-24E9E962 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Optis (Omaha) Cycle Debit
Segment `UNMAPPED` · Source page 513 · Derivation `business_requirement`

- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024305** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Magnetic Stripe — TC-024305 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024305.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024306** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Magnetic Stripe — TC-024306 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024306.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024307** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Magnetic Stripe — TC-024307 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024307.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024308** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Magnetic Stripe — TC-024308 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024308.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024309** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Magnetic Stripe — TC-024309 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024309.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024309.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-024309.step2.cancellation.json`
  - **TC-024310** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Magnetic Stripe — TC-024310 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024310.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024310.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024310.step2.completion.json`
  - **TC-024311** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Magnetic Stripe — TC-024311 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024311.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024311.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024311.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-024311.step3.reversal.json`
  - **TC-024312** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Magnetic Stripe — TC-024312 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024312.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024312.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024312.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024312.step3.timeout-reversal.json`
  - **TC-024313** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Magnetic Stripe — TC-024313 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024313.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024313.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024313.step2.completion.json`
  - **TC-024314** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Magnetic Stripe — TC-024314 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024314.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024314.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024314.step2.completion.json`
  - **TC-024315** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Magnetic Stripe — TC-024315 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024315.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024315.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-024315.step2.cancellation.json`
  - **TC-024316** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Magnetic Stripe — TC-024316 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024316.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024316.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-024316.step2.split-tender.json`
  - **TC-024317** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Magnetic Stripe — TC-024317 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024317.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024317.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-024317.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-024317.step3.cancellation.json`
  - **TC-024318** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Magnetic Stripe — TC-024318 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024318.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024318.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-024318.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024318.step3.totals.json`
  - **TC-024319** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Magnetic Stripe — TC-024319 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024319.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024319.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024319.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024319.step3.totals.json`
  - **TC-024320** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Magnetic Stripe — TC-024320 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024320.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024320.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024320.step2.totals.json`
  - **TC-024321** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Magnetic Stripe — TC-024321 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024321.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024321.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024321.step2.completion.json`
  - **TC-024322** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Magnetic Stripe — TC-024322 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024322.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024323** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device — TC-024323 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024323.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024324** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device — TC-024324 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024324.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024325** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device — TC-024325 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024325.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024326** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device — TC-024326 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024326.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024327** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device — TC-024327 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024327.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024327.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-024327.step2.cancellation.json`
  - **TC-024328** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device — TC-024328 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024328.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024328.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024328.step2.completion.json`
  - **TC-024329** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device — TC-024329 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024329.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024329.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024329.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-024329.step3.reversal.json`
  - **TC-024330** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device — TC-024330 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024330.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024330.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024330.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024330.step3.timeout-reversal.json`
  - **TC-024331** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device — TC-024331 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024331.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024331.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024331.step2.completion.json`
  - **TC-024332** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device — TC-024332 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024332.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024332.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024332.step2.completion.json`
  - **TC-024333** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device — TC-024333 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024333.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024333.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-024333.step2.cancellation.json`
  - **TC-024334** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device — TC-024334 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024334.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024334.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-024334.step2.split-tender.json`
  - **TC-024335** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device — TC-024335 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024335.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024335.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-024335.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-024335.step3.cancellation.json`
  - **TC-024336** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device — TC-024336 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024336.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024336.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-024336.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024336.step3.totals.json`
  - **TC-024337** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device — TC-024337 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024337.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024337.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024337.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024337.step3.totals.json`
  - **TC-024338** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device — TC-024338 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024338.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024338.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024338.step2.totals.json`
  - **TC-024339** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device — TC-024339 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024339.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024339.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024339.step2.completion.json`
  - **TC-024340** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device — TC-024340 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024340.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024377** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device — TC-024377 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024377.json` — 3 segments, 21 elements (8 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = ` (deliberate_violation, pNone); `100.SegmentLength = 141` (spec_derived, pNone)
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024287** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe — TC-024287 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024287.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024288** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe — TC-024288 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024288.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024289** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe — TC-024289 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024289.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024290** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe — TC-024290 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024290.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024291** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe — TC-024291 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024291.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024291.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-024291.step2.cancellation.json`
  - **TC-024292** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe — TC-024292 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024292.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024292.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024292.step2.completion.json`
  - **TC-024293** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe — TC-024293 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024293.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024293.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024293.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-024293.step3.reversal.json`
  - **TC-024294** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe — TC-024294 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024294.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024294.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024294.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024294.step3.timeout-reversal.json`
  - **TC-024295** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe — TC-024295 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024295.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024295.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024295.step2.completion.json`
  - **TC-024296** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe — TC-024296 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024296.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024296.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024296.step2.completion.json`
  - **TC-024297** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe — TC-024297 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024297.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024297.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-024297.step2.cancellation.json`
  - **TC-024298** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe — TC-024298 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024298.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024298.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-024298.step2.split-tender.json`
  - **TC-024299** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe — TC-024299 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024299.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024299.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-024299.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-024299.step3.cancellation.json`
  - **TC-024300** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe — TC-024300 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024300.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024300.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-024300.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024300.step3.totals.json`
  - **TC-024301** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe — TC-024301 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024301.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024301.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024301.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024301.step3.totals.json`
  - **TC-024302** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe — TC-024302 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024302.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024302.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024302.step2.totals.json`
  - **TC-024303** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe — TC-024303 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024303.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024303.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024303.step2.completion.json`
  - **TC-024379** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe — TC-024379 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024379.json` — 3 segments, 21 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.AccountNumber = AAAAAAAAAAAAAAAAAAAAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone)
  - **TC-024380** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe — TC-024380 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024380.json` — 3 segments, 21 elements (8 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 132` (spec_derived, pNone)
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024367** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Contactless Magnetic Stripe — TC-024367 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024367.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-024368** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Contactless Magnetic Stripe — TC-024368 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024368.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-024369** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Contactless Magnetic Stripe — TC-024369 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024369.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-024370** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Contactless Magnetic Stripe — TC-024370 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024370.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-024370.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024370.step2.totals.json`
  - **TC-024371** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Contactless Magnetic Stripe — TC-024371 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024371.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024372** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-024372 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024372.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-024373** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-024373 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024373.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-024374** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-024374 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024374.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-024375** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-024375 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024375.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-024375.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024375.step2.totals.json`
  - **TC-024376** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-024376 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024376.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024362** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Magnetic Stripe — TC-024362 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024362.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-024363** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Magnetic Stripe — TC-024363 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024363.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-024364** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Magnetic Stripe — TC-024364 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024364.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-024365** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Magnetic Stripe — TC-024365 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024365.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-024365.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024365.step2.totals.json`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024208** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024208 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024208.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024209** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024209 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024209.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024210** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024210 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024210.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024212** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024212 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024212.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024213** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024213 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024213.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024214** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024214 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024214.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024215** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024215 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024215.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024216** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024216 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024216.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024218** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024218 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024218.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024219** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024219 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024219.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024226** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024226 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024226.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024227** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024227 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024227.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024228** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024228 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024228.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024229** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024229 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024229.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024230** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024230 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024230.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024230.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-024230.step2.reversal.json`
  - **TC-024231** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024231 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024231.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024231.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024231.step2.timeout-reversal.json`
  - **TC-024232** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024232 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024232.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024232.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-024232.step2.void.json`
  - **TC-024233** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024233 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024233.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024233.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024233.step2.timeout-reversal.json`
  - **TC-024234** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024234 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024234.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024234.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-024234.step2.split-tender.json`
  - **TC-024235** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024235 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024235.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024235.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024235.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024235.step3.timeout-reversal.json`
  - **TC-024236** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024236 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024236.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024236.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024236.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-024236.step3.purchase.json`
  - **TC-024237** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024237 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024237.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024237.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024237.step2.timeout-reversal.json`
  - **TC-024238** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024238 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024238.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024238.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024238.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024238.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024238.step4.timeout-reversal.json`
  - **TC-024239** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024239 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024239.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024239.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-024239.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024239.step3.totals.json`
  - **TC-024240** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024240 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024240.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024240.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024240.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024240.step3.totals.json`
  - **TC-024241** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024241 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024241.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024241.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024241.step2.totals.json`
  - **TC-024243** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024243 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024243.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024244** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024244 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024244.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024246** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe — TC-024246 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024246.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024247** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024247 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024247.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024248** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024248 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024248.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024249** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024249 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024249.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024251** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024251 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024251.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024252** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024252 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024252.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024253** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024253 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024253.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024254** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024254 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024254.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024255** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024255 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024255.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024257** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024257 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024257.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024258** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024258 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024258.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024265** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024265 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024265.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024266** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024266 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024266.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024267** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024267 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024267.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024268** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024268 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024268.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024269** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024269 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024269.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024270** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024270 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024270.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024270.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-024270.step2.reversal.json`
  - **TC-024271** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024271 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024271.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024271.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024271.step2.timeout-reversal.json`
  - **TC-024272** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024272 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024272.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024272.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-024272.step2.void.json`
  - **TC-024273** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024273 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024273.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024273.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024273.step2.timeout-reversal.json`
  - **TC-024274** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024274 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024274.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024274.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-024274.step2.split-tender.json`
  - **TC-024275** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024275 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024275.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024275.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024275.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024275.step3.timeout-reversal.json`
  - **TC-024276** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024276 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024276.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024276.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024276.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-024276.step3.purchase.json`
  - **TC-024277** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024277 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024277.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024277.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024277.step2.timeout-reversal.json`
  - **TC-024278** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024278 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024278.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024278.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024278.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024278.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024278.step4.timeout-reversal.json`
  - **TC-024279** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024279 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024279.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024279.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-024279.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024279.step3.totals.json`
  - **TC-024280** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024280 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024280.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024280.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024280.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024280.step3.totals.json`
  - **TC-024281** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024281 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024281.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024281.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024281.step2.totals.json`
  - **TC-024283** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024283 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024283.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024284** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024284 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024284.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024286** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-024286 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024286.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE@MCC_5542** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024163** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024163 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024163.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024164** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024164 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024164.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024165** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024165 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024165.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024167** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024167 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024167.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024168** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024168 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024168.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024169** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024169 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024169.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024170** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024170 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024170.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024171** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024171 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024171.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024173** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024173 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024173.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024174** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024174 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024174.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024181** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024181 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024181.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024182** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024182 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024182.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024183** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024183 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024183.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024184** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024184 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024184.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024185** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024185 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024185.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024186** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024186 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024186.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024187** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024187 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024187.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024188** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024188 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024188.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024188.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-024188.step2.reversal.json`
  - **TC-024189** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024189 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024189.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024189.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024189.step2.timeout-reversal.json`
  - **TC-024190** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024190 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024190.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024190.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-024190.step2.void.json`
  - **TC-024191** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024191 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024191.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024191.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024191.step2.timeout-reversal.json`
  - **TC-024192** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024192 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024192.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024192.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-024192.step2.split-tender.json`
  - **TC-024193** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024193 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024193.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024193.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024193.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024193.step3.timeout-reversal.json`
  - **TC-024194** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024194 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024194.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024194.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024194.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-024194.step3.purchase.json`
  - **TC-024195** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024195 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024195.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024195.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024195.step2.timeout-reversal.json`
  - **TC-024196** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024196 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024196.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024196.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024196.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024196.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024196.step4.timeout-reversal.json`
  - **TC-024197** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024197 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024197.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024197.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-024197.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024197.step3.totals.json`
  - **TC-024198** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024198 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024198.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024198.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024198.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024198.step3.totals.json`
  - **TC-024199** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024199 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024199.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-024199.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024199.step2.totals.json`
  - **TC-024202** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024202 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024202.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024204** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024204 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024204.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024205** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024205 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024205.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024206** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024206 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024206.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024207** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe — TC-024207 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024207.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024348** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Magnetic Stripe — TC-024348 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024348.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024349** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Magnetic Stripe — TC-024349 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024349.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024350** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Magnetic Stripe — TC-024350 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024350.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024351** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Magnetic Stripe — TC-024351 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024351.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024351.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-024351.step2.void-return.json`
  - **TC-024352** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Magnetic Stripe — TC-024352 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024352.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024352.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-024352.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024352.step3.totals.json`
  - **TC-024353** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Magnetic Stripe — TC-024353 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024353.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024353.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024353.step2.totals.json`
  - **TC-024354** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Magnetic Stripe — TC-024354 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024354.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024355** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Mobile Commerce Device — TC-024355 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024355.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024356** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Mobile Commerce Device — TC-024356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024356.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024357** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Mobile Commerce Device — TC-024357 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024357.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024358** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Mobile Commerce Device — TC-024358 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024358.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024358.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-024358.step2.void-return.json`
  - **TC-024359** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Mobile Commerce Device — TC-024359 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024359.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024359.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-024359.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024359.step3.totals.json`
  - **TC-024360** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Mobile Commerce Device — TC-024360 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024360.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024360.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024360.step2.totals.json`
  - **TC-024361** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Mobile Commerce Device — TC-024361 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024361.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024341** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Magnetic Stripe — TC-024341 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024341.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024342** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Magnetic Stripe — TC-024342 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024342.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024343** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Magnetic Stripe — TC-024343 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024343.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024344** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Magnetic Stripe — TC-024344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024344.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024344.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-024344.step2.void-return.json`
  - **TC-024345** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Magnetic Stripe — TC-024345 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024345.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024345.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-024345.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024345.step3.totals.json`
  - **TC-024346** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Magnetic Stripe — TC-024346 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024346.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024346.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024346.step2.totals.json`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-OPTIS_OMAHA_CYCLE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Optis (Omaha) Cycle Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
