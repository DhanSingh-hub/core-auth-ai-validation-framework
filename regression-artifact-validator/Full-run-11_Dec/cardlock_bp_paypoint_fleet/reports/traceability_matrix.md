# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-ca0560cb64` · Filter `full-atl105` · Selection `{"network": ["CARDLOCK_BP_PAYPOINT"], "platform": ["BUYPASS"], "program": ["FLEET"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:52:14.022382+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:52:15.417653+00:00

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
| Total scenarios / test cases | 88 / 162 |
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
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010021 |  | PASS | test_data/TD-TC-010021.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010022 |  | PASS | test_data/TD-TC-010022.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010023 |  | PASS | test_data/TD-TC-010023.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010024 |  | PASS | step 1: test_data/TD-TC-010024.step1.auth-only.json; step 2: test_data/TD-TC-010024.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010025 |  | PASS | step 1: test_data/TD-TC-010025.step1.auth-only.json; step 2: test_data/TD-TC-010025.step2.completion.json; step 3: test_data/TD-TC-010025.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010026 |  | PASS | step 1: test_data/TD-TC-010026.step1.auth-only.json; step 2: test_data/TD-TC-010026.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010027 |  | PASS | step 1: test_data/TD-TC-010027.step1.auth-only.json; step 2: test_data/TD-TC-010027.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010028 |  | PASS | step 1: test_data/TD-TC-010028.step1.auth-only.json; step 2: test_data/TD-TC-010028.step2.completion.json; step 3: test_data/TD-TC-010028.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010029 |  | PASS | step 1: test_data/TD-TC-010029.step1.auth-only.json; step 2: test_data/TD-TC-010029.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010030 |  | PASS | step 1: test_data/TD-TC-010030.step1.auth-only.json; step 2: test_data/TD-TC-010030.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010031 |  | PASS | test_data/TD-TC-010031.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010080 |  | PASS | test_data/TD-TC-010080.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010044 |  | PASS | test_data/TD-TC-010044.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010045 |  | PASS | test_data/TD-TC-010045.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010046 |  | PASS | test_data/TD-TC-010046.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010047 |  | PASS | step 1: test_data/TD-TC-010047.step1.auth-only.json; step 2: test_data/TD-TC-010047.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010048 |  | PASS | step 1: test_data/TD-TC-010048.step1.auth-only.json; step 2: test_data/TD-TC-010048.step2.completion.json; step 3: test_data/TD-TC-010048.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010049 |  | PASS | step 1: test_data/TD-TC-010049.step1.auth-only.json; step 2: test_data/TD-TC-010049.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010050 |  | PASS | step 1: test_data/TD-TC-010050.step1.auth-only.json; step 2: test_data/TD-TC-010050.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010051 |  | PASS | step 1: test_data/TD-TC-010051.step1.auth-only.json; step 2: test_data/TD-TC-010051.step2.completion.json; step 3: test_data/TD-TC-010051.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010052 |  | PASS | step 1: test_data/TD-TC-010052.step1.auth-only.json; step 2: test_data/TD-TC-010052.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010053 |  | PASS | step 1: test_data/TD-TC-010053.step1.auth-only.json; step 2: test_data/TD-TC-010053.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010054 |  | PASS | test_data/TD-TC-010054.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010009 |  | PASS | test_data/TD-TC-010009.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010010 |  | PASS | test_data/TD-TC-010010.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010011 |  | PASS | test_data/TD-TC-010011.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010012 |  | PASS | step 1: test_data/TD-TC-010012.step1.auth-only.json; step 2: test_data/TD-TC-010012.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010013 |  | PASS | step 1: test_data/TD-TC-010013.step1.auth-only.json; step 2: test_data/TD-TC-010013.step2.completion.json; step 3: test_data/TD-TC-010013.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010014 |  | PASS | step 1: test_data/TD-TC-010014.step1.auth-only.json; step 2: test_data/TD-TC-010014.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010015 |  | PASS | step 1: test_data/TD-TC-010015.step1.auth-only.json; step 2: test_data/TD-TC-010015.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010016 |  | PASS | step 1: test_data/TD-TC-010016.step1.auth-only.json; step 2: test_data/TD-TC-010016.step2.completion.json; step 3: test_data/TD-TC-010016.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010017 |  | PASS | step 1: test_data/TD-TC-010017.step1.auth-only.json; step 2: test_data/TD-TC-010017.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010019 |  | PASS | step 1: test_data/TD-TC-010019.step1.auth-only.json; step 2: test_data/TD-TC-010019.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request | TC-010083 |  | PASS | test_data/TD-TC-010083.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-010032 |  | PASS | test_data/TD-TC-010032.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-010033 |  | PASS | test_data/TD-TC-010033.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-010034 |  | PASS | test_data/TD-TC-010034.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-010035 |  | PASS | step 1: test_data/TD-TC-010035.step1.auth-only.json; step 2: test_data/TD-TC-010035.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-010036 |  | PASS | step 1: test_data/TD-TC-010036.step1.auth-only.json; step 2: test_data/TD-TC-010036.step2.completion.json; step 3: test_data/TD-TC-010036.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-010037 |  | PASS | step 1: test_data/TD-TC-010037.step1.auth-only.json; step 2: test_data/TD-TC-010037.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-010038 |  | PASS | step 1: test_data/TD-TC-010038.step1.auth-only.json; step 2: test_data/TD-TC-010038.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-010039 |  | PASS | step 1: test_data/TD-TC-010039.step1.auth-only.json; step 2: test_data/TD-TC-010039.step2.completion.json; step 3: test_data/TD-TC-010039.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-010040 |  | PASS | step 1: test_data/TD-TC-010040.step1.auth-only.json; step 2: test_data/TD-TC-010040.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-010042 |  | PASS | step 1: test_data/TD-TC-010042.step1.auth-only.json; step 2: test_data/TD-TC-010042.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-010043 |  | PASS | test_data/TD-TC-010043.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request | TC-010082 |  | PASS | test_data/TD-TC-010082.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009913 |  | PASS | test_data/TD-TC-009913.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009914 |  | PASS | test_data/TD-TC-009914.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009916 |  | PASS | test_data/TD-TC-009916.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009917 |  | PASS | test_data/TD-TC-009917.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009918 |  | PASS | test_data/TD-TC-009918.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009919 |  | PASS | test_data/TD-TC-009919.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009921 |  | PASS | test_data/TD-TC-009921.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009922 |  | PASS | test_data/TD-TC-009922.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009927 |  | PASS | test_data/TD-TC-009927.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009928 |  | PASS | test_data/TD-TC-009928.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009929 |  | PASS | test_data/TD-TC-009929.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009930 |  | PASS | test_data/TD-TC-009930.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009933 |  | PASS | step 1: test_data/TD-TC-009933.step1.purchase.json; step 2: test_data/TD-TC-009933.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009934 |  | PASS | step 1: test_data/TD-TC-009934.step1.purchase.json; step 2: test_data/TD-TC-009934.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009935 |  | PASS | step 1: test_data/TD-TC-009935.step1.purchase.json; step 2: test_data/TD-TC-009935.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009936 |  | PASS | step 1: test_data/TD-TC-009936.step1.purchase.json; step 2: test_data/TD-TC-009936.step2.reversal.json; step 3: test_data/TD-TC-009936.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009937 |  | PASS | step 1: test_data/TD-TC-009937.step1.purchase.json; step 2: test_data/TD-TC-009937.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009940 |  | PASS | test_data/TD-TC-009940.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009941 |  | PASS | test_data/TD-TC-009941.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-009943 |  | PASS | test_data/TD-TC-009943.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009977 |  | PASS | test_data/TD-TC-009977.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009978 |  | PASS | test_data/TD-TC-009978.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009980 |  | PASS | test_data/TD-TC-009980.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009981 |  | PASS | test_data/TD-TC-009981.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009982 |  | PASS | test_data/TD-TC-009982.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009983 |  | PASS | test_data/TD-TC-009983.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009985 |  | PASS | test_data/TD-TC-009985.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009986 |  | PASS | test_data/TD-TC-009986.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009991 |  | PASS | test_data/TD-TC-009991.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009992 |  | PASS | test_data/TD-TC-009992.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009993 |  | PASS | test_data/TD-TC-009993.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009994 |  | PASS | test_data/TD-TC-009994.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009997 |  | PASS | test_data/TD-TC-009997.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009998 |  | PASS | step 1: test_data/TD-TC-009998.step1.purchase.json; step 2: test_data/TD-TC-009998.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-009999 |  | PASS | step 1: test_data/TD-TC-009999.step1.purchase.json; step 2: test_data/TD-TC-009999.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010000 |  | PASS | step 1: test_data/TD-TC-010000.step1.purchase.json; step 2: test_data/TD-TC-010000.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010001 |  | PASS | step 1: test_data/TD-TC-010001.step1.purchase.json; step 2: test_data/TD-TC-010001.step2.reversal.json; step 3: test_data/TD-TC-010001.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010002 |  | PASS | step 1: test_data/TD-TC-010002.step1.purchase.json; step 2: test_data/TD-TC-010002.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010005 |  | PASS | test_data/TD-TC-010005.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010006 |  | PASS | test_data/TD-TC-010006.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010008 |  | PASS | test_data/TD-TC-010008.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009872 |  | PASS | test_data/TD-TC-009872.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009873 |  | PASS | test_data/TD-TC-009873.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009875 |  | PASS | test_data/TD-TC-009875.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009876 |  | PASS | test_data/TD-TC-009876.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009877 |  | PASS | test_data/TD-TC-009877.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009878 |  | PASS | test_data/TD-TC-009878.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009880 |  | PASS | test_data/TD-TC-009880.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009881 |  | PASS | test_data/TD-TC-009881.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009887 |  | PASS | test_data/TD-TC-009887.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009888 |  | PASS | test_data/TD-TC-009888.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009889 |  | PASS | test_data/TD-TC-009889.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009890 |  | PASS | test_data/TD-TC-009890.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009891 |  | PASS | test_data/TD-TC-009891.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009894 |  | PASS | test_data/TD-TC-009894.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009895 |  | PASS | test_data/TD-TC-009895.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009896 |  | PASS | step 1: test_data/TD-TC-009896.step1.purchase.json; step 2: test_data/TD-TC-009896.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009897 |  | PASS | step 1: test_data/TD-TC-009897.step1.purchase.json; step 2: test_data/TD-TC-009897.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009898 |  | PASS | step 1: test_data/TD-TC-009898.step1.purchase.json; step 2: test_data/TD-TC-009898.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009899 |  | PASS | step 1: test_data/TD-TC-009899.step1.purchase.json; step 2: test_data/TD-TC-009899.step2.reversal.json; step 3: test_data/TD-TC-009899.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009900 |  | PASS | step 1: test_data/TD-TC-009900.step1.purchase.json; step 2: test_data/TD-TC-009900.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009904 |  | PASS | test_data/TD-TC-009904.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009906 |  | PASS | test_data/TD-TC-009906.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009907 |  | PASS | test_data/TD-TC-009907.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009908 |  | PASS | test_data/TD-TC-009908.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009909 |  | PASS | test_data/TD-TC-009909.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009910 |  | PASS | test_data/TD-TC-009910.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009911 |  | PASS | test_data/TD-TC-009911.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-009912 |  | PASS | test_data/TD-TC-009912.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-009944 |  | PASS | test_data/TD-TC-009944.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-009945 |  | PASS | test_data/TD-TC-009945.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-009947 |  | PASS | test_data/TD-TC-009947.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-009948 |  | PASS | test_data/TD-TC-009948.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-009949 |  | PASS | test_data/TD-TC-009949.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-009950 |  | PASS | test_data/TD-TC-009950.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-009952 |  | PASS | test_data/TD-TC-009952.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-009953 |  | PASS | test_data/TD-TC-009953.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-009959 |  | PASS | test_data/TD-TC-009959.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-009960 |  | PASS | test_data/TD-TC-009960.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-009961 |  | PASS | test_data/TD-TC-009961.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-009962 |  | PASS | test_data/TD-TC-009962.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-009965 |  | PASS | test_data/TD-TC-009965.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-009966 |  | PASS | step 1: test_data/TD-TC-009966.step1.purchase.json; step 2: test_data/TD-TC-009966.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-009967 |  | PASS | step 1: test_data/TD-TC-009967.step1.purchase.json; step 2: test_data/TD-TC-009967.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-009968 |  | PASS | step 1: test_data/TD-TC-009968.step1.purchase.json; step 2: test_data/TD-TC-009968.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-009969 |  | PASS | step 1: test_data/TD-TC-009969.step1.purchase.json; step 2: test_data/TD-TC-009969.step2.reversal.json; step 3: test_data/TD-TC-009969.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-009970 |  | PASS | step 1: test_data/TD-TC-009970.step1.purchase.json; step 2: test_data/TD-TC-009970.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-009973 |  | PASS | test_data/TD-TC-009973.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-009974 |  | PASS | test_data/TD-TC-009974.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-009976 |  | PASS | test_data/TD-TC-009976.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010062 |  | PASS | test_data/TD-TC-010062.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010063 |  | PASS | test_data/TD-TC-010063.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010064 |  | PASS | step 1: test_data/TD-TC-010064.step1.return.json; step 2: test_data/TD-TC-010064.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010065 |  | PASS | step 1: test_data/TD-TC-010065.step1.return.json; step 2: test_data/TD-TC-010065.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010066 |  | PASS | step 1: test_data/TD-TC-010066.step1.return.json; step 2: test_data/TD-TC-010066.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010067 |  | PASS | test_data/TD-TC-010067.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-010074 |  | PASS | test_data/TD-TC-010074.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-010075 |  | PASS | test_data/TD-TC-010075.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-010076 |  | PASS | step 1: test_data/TD-TC-010076.step1.return.json; step 2: test_data/TD-TC-010076.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-010077 |  | PASS | step 1: test_data/TD-TC-010077.step1.return.json; step 2: test_data/TD-TC-010077.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-010078 |  | PASS | step 1: test_data/TD-TC-010078.step1.return.json; step 2: test_data/TD-TC-010078.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-010079 |  | PASS | test_data/TD-TC-010079.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-010055 |  | PASS | test_data/TD-TC-010055.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-010056 |  | PASS | test_data/TD-TC-010056.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-010057 |  | PASS | step 1: test_data/TD-TC-010057.step1.return.json; step 2: test_data/TD-TC-010057.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-010058 |  | PASS | step 1: test_data/TD-TC-010058.step1.return.json; step 2: test_data/TD-TC-010058.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-010059 |  | PASS | step 1: test_data/TD-TC-010059.step1.return.json; step 2: test_data/TD-TC-010059.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-010061 |  | PASS | step 1: test_data/TD-TC-010061.step1.return.json; step 2: test_data/TD-TC-010061.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-010081 |  | PASS | test_data/TD-TC-010081.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-010084 |  | PASS | test_data/TD-TC-010084.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MANUAL | business_scenario | request | TC-010068 |  | PASS | test_data/TD-TC-010068.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MANUAL | business_scenario | request | TC-010069 |  | PASS | test_data/TD-TC-010069.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MANUAL | business_scenario | request | TC-010070 |  | PASS | step 1: test_data/TD-TC-010070.step1.return.json; step 2: test_data/TD-TC-010070.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MANUAL | business_scenario | request | TC-010071 |  | PASS | step 1: test_data/TD-TC-010071.step1.return.json; step 2: test_data/TD-TC-010071.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MANUAL | business_scenario | request | TC-010072 |  | PASS | step 1: test_data/TD-TC-010072.step1.return.json; step 2: test_data/TD-TC-010072.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MANUAL | business_scenario | request | TC-010073 |  | PASS | test_data/TD-TC-010073.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-58E5B5E2 | BUYPASS ATL105 Cardlock (BP PayPoint) Fleet | TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-58E5B5E2 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Cardlock (BP PayPoint) Fleet
Segment `UNMAPPED` · Source page 511 · Derivation `business_requirement`

- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010021** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe — TC-010021 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010021.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010022** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe — TC-010022 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010022.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010023** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe — TC-010023 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010023.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010024** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe — TC-010024 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010024.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010024.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010024.step2.completion.json`
  - **TC-010025** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe — TC-010025 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010025.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010025.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010025.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-010025.step3.reversal.json`
  - **TC-010026** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe — TC-010026 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010026.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010026.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010026.step2.completion.json`
  - **TC-010027** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe — TC-010027 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010027.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010027.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010027.step2.completion.json`
  - **TC-010028** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe — TC-010028 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010028.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010028.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010028.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010028.step3.totals.json`
  - **TC-010029** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe — TC-010029 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010029.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010029.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010029.step2.totals.json`
  - **TC-010030** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe — TC-010030 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010030.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010030.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010030.step2.completion.json`
  - **TC-010031** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe — TC-010031 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010031.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010080** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe — TC-010080 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010080.json` — 5 segments, 42 elements (20 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010044** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010044 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010044.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010045** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010045 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010045.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010046** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010046 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010046.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010047** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010047 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010047.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010047.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010047.step2.completion.json`
  - **TC-010048** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010048 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010048.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010048.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010048.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-010048.step3.reversal.json`
  - **TC-010049** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010049 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010049.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010049.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010049.step2.completion.json`
  - **TC-010050** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010050 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010050.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010050.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010050.step2.completion.json`
  - **TC-010051** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010051 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010051.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010051.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010051.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010051.step3.totals.json`
  - **TC-010052** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010052 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010052.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010052.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010052.step2.totals.json`
  - **TC-010053** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010053 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010053.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010053.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010053.step2.completion.json`
  - **TC-010054** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010054 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010054.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010009** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Magnetic Stripe — TC-010009 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010009.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010010** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Magnetic Stripe — TC-010010 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010010.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010011** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Magnetic Stripe — TC-010011 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010011.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010012** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Magnetic Stripe — TC-010012 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010012.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010012.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010012.step2.completion.json`
  - **TC-010013** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Magnetic Stripe — TC-010013 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010013.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010013.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010013.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-010013.step3.reversal.json`
  - **TC-010014** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Magnetic Stripe — TC-010014 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010014.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010014.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010014.step2.completion.json`
  - **TC-010015** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Magnetic Stripe — TC-010015 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010015.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010015.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010015.step2.completion.json`
  - **TC-010016** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Magnetic Stripe — TC-010016 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010016.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010016.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010016.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010016.step3.totals.json`
  - **TC-010017** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Magnetic Stripe — TC-010017 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010017.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010017.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010017.step2.totals.json`
  - **TC-010019** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Magnetic Stripe — TC-010019 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010019.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010019.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010019.step2.completion.json`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010083** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Magnetic Stripe — TC-010083 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010083.json` — 5 segments, 42 elements (19 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MANUAL** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010032** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Manual / Keyed — TC-010032 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010032.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010033** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Manual / Keyed — TC-010033 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010033.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3083` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010034** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Manual / Keyed — TC-010034 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010034.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010035** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Manual / Keyed — TC-010035 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010035.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010035.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010035.step2.completion.json`
  - **TC-010036** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Manual / Keyed — TC-010036 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010036.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010036.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010036.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-010036.step3.reversal.json`
  - **TC-010037** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Manual / Keyed — TC-010037 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010037.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010037.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010037.step2.completion.json`
  - **TC-010038** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Manual / Keyed — TC-010038 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010038.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010038.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010038.step2.completion.json`
  - **TC-010039** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Manual / Keyed — TC-010039 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010039.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010039.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010039.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010039.step3.totals.json`
  - **TC-010040** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Manual / Keyed — TC-010040 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010040.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010040.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010040.step2.totals.json`
  - **TC-010042** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Manual / Keyed — TC-010042 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010042.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010042.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010042.step2.completion.json`
  - **TC-010043** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Manual / Keyed — TC-010043 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010043.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010082** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Manual / Keyed — TC-010082 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010082.json` — 5 segments, 42 elements (20 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 081` (spec_derived, pNone)
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009913** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-009913 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009913.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009914** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-009914 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009914.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009916** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-009916 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009916.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009917** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-009917 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009917.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009918** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-009918 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009918.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009919** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-009919 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009919.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009921** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-009921 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009921.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009922** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-009922 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009922.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009927** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-009927 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009927.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009928** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-009928 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009928.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009929** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-009929 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009929.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009930** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-009930 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009930.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009933** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-009933 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009933.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009933.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-009933.step2.reversal.json`
  - **TC-009934** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-009934 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009934.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009934.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-009934.step2.void.json`
  - **TC-009935** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-009935 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009935.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009935.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-009935.step2.split-tender.json`
  - **TC-009936** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-009936 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009936.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009936.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-009936.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009936.step3.totals.json`
  - **TC-009937** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-009937 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009937.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009937.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009937.step2.totals.json`
  - **TC-009940** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-009940 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009940.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009941** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-009941 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009941.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009943** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-009943 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009943.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009977** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-009977 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009977.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009978** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-009978 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009978.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009980** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-009980 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009980.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009981** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-009981 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009981.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009982** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-009982 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009982.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009983** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-009983 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009983.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009985** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-009985 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009985.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009986** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-009986 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009986.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009991** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-009991 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009991.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009992** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-009992 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009992.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009993** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-009993 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009993.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009994** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-009994 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009994.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009997** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-009997 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009997.json` — 6 segments, 51 elements (24 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009998** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-009998 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009998.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009998.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-009998.step2.reversal.json`
  - **TC-009999** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-009999 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009999.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009999.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-009999.step2.void.json`
  - **TC-010000** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010000 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010000.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010000.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-010000.step2.split-tender.json`
  - **TC-010001** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010001 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010001.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010001.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010001.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010001.step3.totals.json`
  - **TC-010002** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010002 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010002.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010002.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010002.step2.totals.json`
  - **TC-010005** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010005 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010005.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010006** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010006 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010006.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010008** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010008 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010008.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009872** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009872 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009872.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009873** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009873 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009873.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009875** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009875 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009875.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009876** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009876 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009876.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009877** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009877 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009877.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009878** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009878 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009878.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009880** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009880 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009880.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009881** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009881 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009881.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009887** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009887 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009887.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009888** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009888 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009888.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009889** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009889 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009889.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009890** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009890 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009890.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009891** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009891 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009891.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009894** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009894 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009894.json` — 5 segments, 52 elements (24 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009895** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009895 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009895.json` — 5 segments, 49 elements (21 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009896** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009896 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009896.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009896.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-009896.step2.reversal.json`
  - **TC-009897** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009897 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009897.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009897.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-009897.step2.void.json`
  - **TC-009898** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009898 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009898.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009898.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-009898.step2.split-tender.json`
  - **TC-009899** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009899 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009899.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009899.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-009899.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009899.step3.totals.json`
  - **TC-009900** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009900 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009900.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009900.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009900.step2.totals.json`
  - **TC-009904** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009904 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009904.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009906** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009906 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009906.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009907** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009907 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009907.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009908** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009908 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009908.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009909** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009909 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009909.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Z053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009910** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009910 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009910.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009911** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009911 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009911.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-009912** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-009912 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009912.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-009944** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-009944 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009944.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-009945** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-009945 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009945.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0083` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-009947** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-009947 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009947.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-009948** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-009948 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009948.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-009949** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-009949 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009949.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-009950** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-009950 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009950.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-009952** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-009952 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009952.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-009953** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-009953 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009953.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-009959** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-009959 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009959.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-009960** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-009960 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009960.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-009961** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-009961 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009961.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-009962** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-009962 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009962.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-009965** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-009965 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009965.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-009966** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-009966 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009966.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009966.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-009966.step2.reversal.json`
  - **TC-009967** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-009967 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009967.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009967.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-009967.step2.void.json`
  - **TC-009968** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-009968 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009968.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009968.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-009968.step2.split-tender.json`
  - **TC-009969** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-009969 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009969.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009969.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-009969.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-009969.step3.totals.json`
  - **TC-009970** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-009970 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009970.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-009970.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-009970.step2.totals.json`
  - **TC-009973** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-009973 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009973.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-009974** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-009974 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009974.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-009976** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-009976 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-009976.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010062** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe — TC-010062 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010062.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010063** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe — TC-010063 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010063.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010064** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe — TC-010064 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010064.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010064.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010064.step2.reversal.json`
  - **TC-010065** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe — TC-010065 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010065.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010065.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010065.step2.reversal.json`
  - **TC-010066** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe — TC-010066 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010066.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010066.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010066.step2.totals.json`
  - **TC-010067** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe — TC-010067 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010067.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010074** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-010074 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010074.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010075** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-010075 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010075.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010076** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-010076 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010076.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010076.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010076.step2.reversal.json`
  - **TC-010077** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-010077 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010077.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010077.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010077.step2.reversal.json`
  - **TC-010078** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-010078 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010078.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010078.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010078.step2.totals.json`
  - **TC-010079** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-010079 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010079.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MAGSTRIPE** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010055** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe — TC-010055 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010055.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010056** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe — TC-010056 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010056.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010057** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe — TC-010057 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010057.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010057.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010057.step2.reversal.json`
  - **TC-010058** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe — TC-010058 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010058.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010058.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010058.step2.reversal.json`
  - **TC-010059** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe — TC-010059 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010059.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010059.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010059.step2.totals.json`
  - **TC-010061** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe — TC-010061 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010061.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010061.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-010061.step2.void-return.json`
  - **TC-010081** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe — TC-010081 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010081.json` — 5 segments, 41 elements (19 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-010084** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe — TC-010084 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010084.json` — 5 segments, 41 elements (19 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 114` (spec_derived, pNone)
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MANUAL** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010068** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Manual / Keyed — TC-010068 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010068.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010069** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Manual / Keyed — TC-010069 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010069.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7083` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010070** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Manual / Keyed — TC-010070 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010070.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010070.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010070.step2.reversal.json`
  - **TC-010071** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Manual / Keyed — TC-010071 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010071.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010071.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010071.step2.reversal.json`
  - **TC-010072** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Manual / Keyed — TC-010072 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010072.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010072.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010072.step2.totals.json`
  - **TC-010073** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Manual / Keyed — TC-010073 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010073.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-CARDLOCK_BP_PAYPOINT-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Cardlock (BP PayPoint) Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
