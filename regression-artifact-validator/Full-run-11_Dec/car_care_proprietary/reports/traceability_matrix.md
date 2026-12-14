# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-364049c63d` · Filter `full-atl105` · Selection `{"network": ["CAR_CARE"], "platform": ["BUYPASS"], "program": ["PROPRIETARY"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T13:13:25.474560+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T13:13:27.358929+00:00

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
| Total scenarios / test cases | 155 / 312 |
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
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013167 |  | PASS | test_data/TD-TC-013167.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013168 |  | PASS | step 1: test_data/TD-TC-013168.step1.account-verification.json; step 2: test_data/TD-TC-013168.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013169 |  | PASS | test_data/TD-TC-013169.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-013176 |  | PASS | test_data/TD-TC-013176.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-013177 |  | PASS | step 1: test_data/TD-TC-013177.step1.account-verification.json; step 2: test_data/TD-TC-013177.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-013178 |  | PASS | test_data/TD-TC-013178.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-013173 |  | PASS | test_data/TD-TC-013173.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-013174 |  | PASS | step 1: test_data/TD-TC-013174.step1.account-verification.json; step 2: test_data/TD-TC-013174.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-013175 |  | PASS | test_data/TD-TC-013175.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-013162 |  | PASS | test_data/TD-TC-013162.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-013163 |  | PASS | step 1: test_data/TD-TC-013163.step1.account-verification.json; step 2: test_data/TD-TC-013163.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-013164 |  | PASS | test_data/TD-TC-013164.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-013165 |  | PASS | test_data/TD-TC-013165.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-013166 |  | PASS | test_data/TD-TC-013166.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-013170 |  | PASS | test_data/TD-TC-013170.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-013171 |  | PASS | step 1: test_data/TD-TC-013171.step1.account-verification.json; step 2: test_data/TD-TC-013171.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-013172 |  | PASS | test_data/TD-TC-013172.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013072 |  | PASS | test_data/TD-TC-013072.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013073 |  | PASS | step 1: test_data/TD-TC-013073.step1.auth-only.json; step 2: test_data/TD-TC-013073.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013074 |  | PASS | step 1: test_data/TD-TC-013074.step1.auth-only.json; step 2: test_data/TD-TC-013074.step2.completion.json; step 3: test_data/TD-TC-013074.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013075 |  | PASS | step 1: test_data/TD-TC-013075.step1.auth-only.json; step 2: test_data/TD-TC-013075.step2.completion.json; step 3: test_data/TD-TC-013075.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013076 |  | PASS | step 1: test_data/TD-TC-013076.step1.auth-only.json; step 2: test_data/TD-TC-013076.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013077 |  | PASS | step 1: test_data/TD-TC-013077.step1.auth-only.json; step 2: test_data/TD-TC-013077.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013078 |  | PASS | step 1: test_data/TD-TC-013078.step1.auth-only.json; step 2: test_data/TD-TC-013078.step2.completion.json; step 3: test_data/TD-TC-013078.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013079 |  | PASS | step 1: test_data/TD-TC-013079.step1.auth-only.json; step 2: test_data/TD-TC-013079.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013080 |  | PASS | step 1: test_data/TD-TC-013080.step1.auth-only.json; step 2: test_data/TD-TC-013080.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013081 |  | PASS | test_data/TD-TC-013081.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013102 |  | PASS | test_data/TD-TC-013102.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013103 |  | PASS | step 1: test_data/TD-TC-013103.step1.auth-only.json; step 2: test_data/TD-TC-013103.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013104 |  | PASS | step 1: test_data/TD-TC-013104.step1.auth-only.json; step 2: test_data/TD-TC-013104.step2.completion.json; step 3: test_data/TD-TC-013104.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013105 |  | PASS | step 1: test_data/TD-TC-013105.step1.auth-only.json; step 2: test_data/TD-TC-013105.step2.completion.json; step 3: test_data/TD-TC-013105.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013106 |  | PASS | step 1: test_data/TD-TC-013106.step1.auth-only.json; step 2: test_data/TD-TC-013106.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013107 |  | PASS | step 1: test_data/TD-TC-013107.step1.auth-only.json; step 2: test_data/TD-TC-013107.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013108 |  | PASS | step 1: test_data/TD-TC-013108.step1.auth-only.json; step 2: test_data/TD-TC-013108.step2.completion.json; step 3: test_data/TD-TC-013108.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013109 |  | PASS | step 1: test_data/TD-TC-013109.step1.auth-only.json; step 2: test_data/TD-TC-013109.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013110 |  | PASS | step 1: test_data/TD-TC-013110.step1.auth-only.json; step 2: test_data/TD-TC-013110.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-013111 |  | PASS | test_data/TD-TC-013111.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013036 |  | PASS | test_data/TD-TC-013036.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013037 |  | PASS | step 1: test_data/TD-TC-013037.step1.auth-only.json; step 2: test_data/TD-TC-013037.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013038 |  | PASS | step 1: test_data/TD-TC-013038.step1.auth-only.json; step 2: test_data/TD-TC-013038.step2.completion.json; step 3: test_data/TD-TC-013038.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013039 |  | PASS | step 1: test_data/TD-TC-013039.step1.auth-only.json; step 2: test_data/TD-TC-013039.step2.completion.json; step 3: test_data/TD-TC-013039.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013040 |  | PASS | step 1: test_data/TD-TC-013040.step1.auth-only.json; step 2: test_data/TD-TC-013040.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013041 |  | PASS | step 1: test_data/TD-TC-013041.step1.auth-only.json; step 2: test_data/TD-TC-013041.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013042 |  | PASS | step 1: test_data/TD-TC-013042.step1.auth-only.json; step 2: test_data/TD-TC-013042.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013043 |  | PASS | step 1: test_data/TD-TC-013043.step1.auth-only.json; step 2: test_data/TD-TC-013043.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013044 |  | PASS | step 1: test_data/TD-TC-013044.step1.auth-only.json; step 2: test_data/TD-TC-013044.step2.completion.json; step 3: test_data/TD-TC-013044.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013045 |  | PASS | step 1: test_data/TD-TC-013045.step1.auth-only.json; step 2: test_data/TD-TC-013045.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013046 |  | PASS | test_data/TD-TC-013046.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-013047 |  | PASS | step 1: test_data/TD-TC-013047.step1.auth-only.json; step 2: test_data/TD-TC-013047.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013049 |  | PASS | test_data/TD-TC-013049.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013050 |  | PASS | step 1: test_data/TD-TC-013050.step1.auth-only.json; step 2: test_data/TD-TC-013050.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013051 |  | PASS | step 1: test_data/TD-TC-013051.step1.auth-only.json; step 2: test_data/TD-TC-013051.step2.completion.json; step 3: test_data/TD-TC-013051.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013052 |  | PASS | step 1: test_data/TD-TC-013052.step1.auth-only.json; step 2: test_data/TD-TC-013052.step2.completion.json; step 3: test_data/TD-TC-013052.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013053 |  | PASS | step 1: test_data/TD-TC-013053.step1.auth-only.json; step 2: test_data/TD-TC-013053.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013054 |  | PASS | step 1: test_data/TD-TC-013054.step1.auth-only.json; step 2: test_data/TD-TC-013054.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013055 |  | PASS | step 1: test_data/TD-TC-013055.step1.auth-only.json; step 2: test_data/TD-TC-013055.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013056 |  | PASS | step 1: test_data/TD-TC-013056.step1.auth-only.json; step 2: test_data/TD-TC-013056.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013057 |  | PASS | step 1: test_data/TD-TC-013057.step1.auth-only.json; step 2: test_data/TD-TC-013057.step2.completion.json; step 3: test_data/TD-TC-013057.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013058 |  | PASS | step 1: test_data/TD-TC-013058.step1.auth-only.json; step 2: test_data/TD-TC-013058.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013059 |  | PASS | test_data/TD-TC-013059.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-013060 |  | PASS | step 1: test_data/TD-TC-013060.step1.auth-only.json; step 2: test_data/TD-TC-013060.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013092 |  | PASS | test_data/TD-TC-013092.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013093 |  | PASS | step 1: test_data/TD-TC-013093.step1.auth-only.json; step 2: test_data/TD-TC-013093.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013094 |  | PASS | step 1: test_data/TD-TC-013094.step1.auth-only.json; step 2: test_data/TD-TC-013094.step2.completion.json; step 3: test_data/TD-TC-013094.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013095 |  | PASS | step 1: test_data/TD-TC-013095.step1.auth-only.json; step 2: test_data/TD-TC-013095.step2.completion.json; step 3: test_data/TD-TC-013095.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013096 |  | PASS | step 1: test_data/TD-TC-013096.step1.auth-only.json; step 2: test_data/TD-TC-013096.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013097 |  | PASS | step 1: test_data/TD-TC-013097.step1.auth-only.json; step 2: test_data/TD-TC-013097.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013098 |  | PASS | step 1: test_data/TD-TC-013098.step1.auth-only.json; step 2: test_data/TD-TC-013098.step2.completion.json; step 3: test_data/TD-TC-013098.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013099 |  | PASS | step 1: test_data/TD-TC-013099.step1.auth-only.json; step 2: test_data/TD-TC-013099.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013100 |  | PASS | step 1: test_data/TD-TC-013100.step1.auth-only.json; step 2: test_data/TD-TC-013100.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-013101 |  | PASS | test_data/TD-TC-013101.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013062 |  | PASS | test_data/TD-TC-013062.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013063 |  | PASS | step 1: test_data/TD-TC-013063.step1.auth-only.json; step 2: test_data/TD-TC-013063.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013064 |  | PASS | step 1: test_data/TD-TC-013064.step1.auth-only.json; step 2: test_data/TD-TC-013064.step2.completion.json; step 3: test_data/TD-TC-013064.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013065 |  | PASS | step 1: test_data/TD-TC-013065.step1.auth-only.json; step 2: test_data/TD-TC-013065.step2.completion.json; step 3: test_data/TD-TC-013065.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013066 |  | PASS | step 1: test_data/TD-TC-013066.step1.auth-only.json; step 2: test_data/TD-TC-013066.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013067 |  | PASS | step 1: test_data/TD-TC-013067.step1.auth-only.json; step 2: test_data/TD-TC-013067.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013068 |  | PASS | step 1: test_data/TD-TC-013068.step1.auth-only.json; step 2: test_data/TD-TC-013068.step2.completion.json; step 3: test_data/TD-TC-013068.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013069 |  | PASS | step 1: test_data/TD-TC-013069.step1.auth-only.json; step 2: test_data/TD-TC-013069.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-013070 |  | PASS | step 1: test_data/TD-TC-013070.step1.auth-only.json; step 2: test_data/TD-TC-013070.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MANUAL | business_scenario | request | TC-013082 |  | PASS | test_data/TD-TC-013082.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MANUAL | business_scenario | request | TC-013083 |  | PASS | step 1: test_data/TD-TC-013083.step1.auth-only.json; step 2: test_data/TD-TC-013083.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MANUAL | business_scenario | request | TC-013084 |  | PASS | step 1: test_data/TD-TC-013084.step1.auth-only.json; step 2: test_data/TD-TC-013084.step2.completion.json; step 3: test_data/TD-TC-013084.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MANUAL | business_scenario | request | TC-013085 |  | PASS | step 1: test_data/TD-TC-013085.step1.auth-only.json; step 2: test_data/TD-TC-013085.step2.completion.json; step 3: test_data/TD-TC-013085.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MANUAL | business_scenario | request | TC-013086 |  | PASS | step 1: test_data/TD-TC-013086.step1.auth-only.json; step 2: test_data/TD-TC-013086.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MANUAL | business_scenario | request | TC-013087 |  | PASS | step 1: test_data/TD-TC-013087.step1.auth-only.json; step 2: test_data/TD-TC-013087.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MANUAL | business_scenario | request | TC-013088 |  | PASS | step 1: test_data/TD-TC-013088.step1.auth-only.json; step 2: test_data/TD-TC-013088.step2.completion.json; step 3: test_data/TD-TC-013088.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MANUAL | business_scenario | request | TC-013089 |  | PASS | step 1: test_data/TD-TC-013089.step1.auth-only.json; step 2: test_data/TD-TC-013089.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MANUAL | business_scenario | request | TC-013090 |  | PASS | step 1: test_data/TD-TC-013090.step1.auth-only.json; step 2: test_data/TD-TC-013090.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MANUAL | business_scenario | request | TC-013091 |  | PASS | test_data/TD-TC-013091.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-013112 |  | PASS | test_data/TD-TC-013112.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-013113 |  | PASS | step 1: test_data/TD-TC-013113.step1.moto-auth-only.json; step 2: test_data/TD-TC-013113.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-013114 |  | PASS | step 1: test_data/TD-TC-013114.step1.moto-auth-only.json; step 2: test_data/TD-TC-013114.step2.completion.json; step 3: test_data/TD-TC-013114.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-013115 |  | PASS | step 1: test_data/TD-TC-013115.step1.moto-auth-only.json; step 2: test_data/TD-TC-013115.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-013116 |  | PASS | step 1: test_data/TD-TC-013116.step1.moto-auth-only.json; step 2: test_data/TD-TC-013116.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-013117 |  | PASS | test_data/TD-TC-013117.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-013118 |  | PASS | test_data/TD-TC-013118.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-013119 |  | PASS | test_data/TD-TC-013119.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-013120 |  | PASS | test_data/TD-TC-013120.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-013121 |  | PASS | test_data/TD-TC-013121.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-013122 |  | PASS | test_data/TD-TC-013122.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-013123 |  | PASS | test_data/TD-TC-013123.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-013124 |  | PASS | test_data/TD-TC-013124.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-013026 |  | PASS | test_data/TD-TC-013026.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-013027 |  | PASS | step 1: test_data/TD-TC-013027.step1.moto-purchase.json; step 2: test_data/TD-TC-013027.step2.moto-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-013028 |  | PASS | step 1: test_data/TD-TC-013028.step1.moto-purchase.json; step 2: test_data/TD-TC-013028.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-013029 |  | PASS | step 1: test_data/TD-TC-013029.step1.moto-purchase.json; step 2: test_data/TD-TC-013029.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-013030 |  | PASS | step 1: test_data/TD-TC-013030.step1.moto-purchase.json; step 2: test_data/TD-TC-013030.step2.timeout-reversal.json; step 3: test_data/TD-TC-013030.step3.moto-purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-013031 |  | PASS | step 1: test_data/TD-TC-013031.step1.moto-purchase.json; step 2: test_data/TD-TC-013031.step2.moto-reversal.json; step 3: test_data/TD-TC-013031.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-013032 |  | PASS | step 1: test_data/TD-TC-013032.step1.moto-purchase.json; step 2: test_data/TD-TC-013032.step2.timeout-reversal.json; step 3: test_data/TD-TC-013032.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-013033 |  | PASS | step 1: test_data/TD-TC-013033.step1.moto-purchase.json; step 2: test_data/TD-TC-013033.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-013034 |  | PASS | test_data/TD-TC-013034.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-013035 |  | PASS | test_data/TD-TC-013035.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012904 |  | PASS | test_data/TD-TC-012904.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012906 |  | PASS | test_data/TD-TC-012906.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012907 |  | PASS | test_data/TD-TC-012907.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012908 |  | PASS | test_data/TD-TC-012908.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012910 |  | PASS | test_data/TD-TC-012910.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012911 |  | PASS | test_data/TD-TC-012911.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012915 |  | PASS | test_data/TD-TC-012915.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012916 |  | PASS | test_data/TD-TC-012916.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012917 |  | PASS | test_data/TD-TC-012917.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012918 |  | PASS | step 1: test_data/TD-TC-012918.step1.purchase.json; step 2: test_data/TD-TC-012918.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012919 |  | PASS | step 1: test_data/TD-TC-012919.step1.purchase.json; step 2: test_data/TD-TC-012919.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012920 |  | PASS | step 1: test_data/TD-TC-012920.step1.purchase.json; step 2: test_data/TD-TC-012920.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012921 |  | PASS | step 1: test_data/TD-TC-012921.step1.purchase.json; step 2: test_data/TD-TC-012921.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012922 |  | PASS | step 1: test_data/TD-TC-012922.step1.purchase.json; step 2: test_data/TD-TC-012922.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012923 |  | PASS | step 1: test_data/TD-TC-012923.step1.purchase.json; step 2: test_data/TD-TC-012923.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012924 |  | PASS | step 1: test_data/TD-TC-012924.step1.purchase.json; step 2: test_data/TD-TC-012924.step2.timeout-reversal.json; step 3: test_data/TD-TC-012924.step3.timeout-reversal.json; step 4: test_data/TD-TC-012924.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012925 |  | PASS | step 1: test_data/TD-TC-012925.step1.purchase.json; step 2: test_data/TD-TC-012925.step2.reversal.json; step 3: test_data/TD-TC-012925.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012926 |  | PASS | step 1: test_data/TD-TC-012926.step1.purchase.json; step 2: test_data/TD-TC-012926.step2.timeout-reversal.json; step 3: test_data/TD-TC-012926.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012927 |  | PASS | step 1: test_data/TD-TC-012927.step1.purchase.json; step 2: test_data/TD-TC-012927.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012930 |  | PASS | test_data/TD-TC-012930.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012931 |  | PASS | test_data/TD-TC-012931.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-012933 |  | PASS | test_data/TD-TC-012933.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012995 |  | PASS | test_data/TD-TC-012995.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012997 |  | PASS | test_data/TD-TC-012997.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012998 |  | PASS | test_data/TD-TC-012998.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-012999 |  | PASS | test_data/TD-TC-012999.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013001 |  | PASS | test_data/TD-TC-013001.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013002 |  | PASS | test_data/TD-TC-013002.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013006 |  | PASS | test_data/TD-TC-013006.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013007 |  | PASS | test_data/TD-TC-013007.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013008 |  | PASS | test_data/TD-TC-013008.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013009 |  | PASS | test_data/TD-TC-013009.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013010 |  | PASS | step 1: test_data/TD-TC-013010.step1.purchase.json; step 2: test_data/TD-TC-013010.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013011 |  | PASS | step 1: test_data/TD-TC-013011.step1.purchase.json; step 2: test_data/TD-TC-013011.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013012 |  | PASS | step 1: test_data/TD-TC-013012.step1.purchase.json; step 2: test_data/TD-TC-013012.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013013 |  | PASS | step 1: test_data/TD-TC-013013.step1.purchase.json; step 2: test_data/TD-TC-013013.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013014 |  | PASS | step 1: test_data/TD-TC-013014.step1.purchase.json; step 2: test_data/TD-TC-013014.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013015 |  | PASS | step 1: test_data/TD-TC-013015.step1.purchase.json; step 2: test_data/TD-TC-013015.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013016 |  | PASS | step 1: test_data/TD-TC-013016.step1.purchase.json; step 2: test_data/TD-TC-013016.step2.timeout-reversal.json; step 3: test_data/TD-TC-013016.step3.timeout-reversal.json; step 4: test_data/TD-TC-013016.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013017 |  | PASS | step 1: test_data/TD-TC-013017.step1.purchase.json; step 2: test_data/TD-TC-013017.step2.reversal.json; step 3: test_data/TD-TC-013017.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013018 |  | PASS | step 1: test_data/TD-TC-013018.step1.purchase.json; step 2: test_data/TD-TC-013018.step2.timeout-reversal.json; step 3: test_data/TD-TC-013018.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013019 |  | PASS | step 1: test_data/TD-TC-013019.step1.purchase.json; step 2: test_data/TD-TC-013019.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013022 |  | PASS | test_data/TD-TC-013022.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013023 |  | PASS | test_data/TD-TC-013023.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-013025 |  | PASS | test_data/TD-TC-013025.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-012806 |  | PASS | test_data/TD-TC-012806.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-012808 |  | PASS | test_data/TD-TC-012808.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-012809 |  | PASS | test_data/TD-TC-012809.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-012810 |  | PASS | test_data/TD-TC-012810.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-012812 |  | PASS | test_data/TD-TC-012812.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-012813 |  | PASS | test_data/TD-TC-012813.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-012817 |  | PASS | test_data/TD-TC-012817.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-012818 |  | PASS | test_data/TD-TC-012818.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-012819 |  | PASS | test_data/TD-TC-012819.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-012820 |  | PASS | test_data/TD-TC-012820.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-012822 |  | PASS | step 1: test_data/TD-TC-012822.step1.purchase.json; step 2: test_data/TD-TC-012822.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-012823 |  | PASS | step 1: test_data/TD-TC-012823.step1.purchase.json; step 2: test_data/TD-TC-012823.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-012824 |  | PASS | step 1: test_data/TD-TC-012824.step1.purchase.json; step 2: test_data/TD-TC-012824.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-012825 |  | PASS | step 1: test_data/TD-TC-012825.step1.purchase.json; step 2: test_data/TD-TC-012825.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-012826 |  | PASS | step 1: test_data/TD-TC-012826.step1.purchase.json; step 2: test_data/TD-TC-012826.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-012827 |  | PASS | step 1: test_data/TD-TC-012827.step1.purchase.json; step 2: test_data/TD-TC-012827.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-012828 |  | PASS | step 1: test_data/TD-TC-012828.step1.purchase.json; step 2: test_data/TD-TC-012828.step2.timeout-reversal.json; step 3: test_data/TD-TC-012828.step3.timeout-reversal.json; step 4: test_data/TD-TC-012828.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-012829 |  | PASS | step 1: test_data/TD-TC-012829.step1.purchase.json; step 2: test_data/TD-TC-012829.step2.reversal.json; step 3: test_data/TD-TC-012829.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-012830 |  | PASS | step 1: test_data/TD-TC-012830.step1.purchase.json; step 2: test_data/TD-TC-012830.step2.timeout-reversal.json; step 3: test_data/TD-TC-012830.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-012831 |  | PASS | step 1: test_data/TD-TC-012831.step1.purchase.json; step 2: test_data/TD-TC-012831.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-012835 |  | PASS | test_data/TD-TC-012835.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-012837 |  | PASS | test_data/TD-TC-012837.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT | business_scenario | request | TC-013183 |  | PASS | test_data/TD-TC-013183.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request | TC-013185 |  | PASS | test_data/TD-TC-013185.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-012838 |  | PASS | test_data/TD-TC-012838.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-012840 |  | PASS | test_data/TD-TC-012840.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-012841 |  | PASS | test_data/TD-TC-012841.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-012842 |  | PASS | test_data/TD-TC-012842.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-012844 |  | PASS | test_data/TD-TC-012844.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-012845 |  | PASS | test_data/TD-TC-012845.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-012849 |  | PASS | test_data/TD-TC-012849.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-012850 |  | PASS | test_data/TD-TC-012850.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-012851 |  | PASS | test_data/TD-TC-012851.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-012853 |  | PASS | step 1: test_data/TD-TC-012853.step1.purchase.json; step 2: test_data/TD-TC-012853.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-012854 |  | PASS | step 1: test_data/TD-TC-012854.step1.purchase.json; step 2: test_data/TD-TC-012854.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-012855 |  | PASS | step 1: test_data/TD-TC-012855.step1.purchase.json; step 2: test_data/TD-TC-012855.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-012856 |  | PASS | step 1: test_data/TD-TC-012856.step1.purchase.json; step 2: test_data/TD-TC-012856.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-012857 |  | PASS | step 1: test_data/TD-TC-012857.step1.purchase.json; step 2: test_data/TD-TC-012857.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-012858 |  | PASS | step 1: test_data/TD-TC-012858.step1.purchase.json; step 2: test_data/TD-TC-012858.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-012859 |  | PASS | step 1: test_data/TD-TC-012859.step1.purchase.json; step 2: test_data/TD-TC-012859.step2.timeout-reversal.json; step 3: test_data/TD-TC-012859.step3.timeout-reversal.json; step 4: test_data/TD-TC-012859.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-012860 |  | PASS | step 1: test_data/TD-TC-012860.step1.purchase.json; step 2: test_data/TD-TC-012860.step2.reversal.json; step 3: test_data/TD-TC-012860.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-012861 |  | PASS | step 1: test_data/TD-TC-012861.step1.purchase.json; step 2: test_data/TD-TC-012861.step2.timeout-reversal.json; step 3: test_data/TD-TC-012861.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-012862 |  | PASS | step 1: test_data/TD-TC-012862.step1.purchase.json; step 2: test_data/TD-TC-012862.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-012866 |  | PASS | test_data/TD-TC-012866.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-012868 |  | PASS | test_data/TD-TC-012868.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-013182 |  | PASS | test_data/TD-TC-013182.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012965 |  | PASS | test_data/TD-TC-012965.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012967 |  | PASS | test_data/TD-TC-012967.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012968 |  | PASS | test_data/TD-TC-012968.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012969 |  | PASS | test_data/TD-TC-012969.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012971 |  | PASS | test_data/TD-TC-012971.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012972 |  | PASS | test_data/TD-TC-012972.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012976 |  | PASS | test_data/TD-TC-012976.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012977 |  | PASS | test_data/TD-TC-012977.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012978 |  | PASS | test_data/TD-TC-012978.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012979 |  | PASS | step 1: test_data/TD-TC-012979.step1.purchase.json; step 2: test_data/TD-TC-012979.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012980 |  | PASS | step 1: test_data/TD-TC-012980.step1.purchase.json; step 2: test_data/TD-TC-012980.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012981 |  | PASS | step 1: test_data/TD-TC-012981.step1.purchase.json; step 2: test_data/TD-TC-012981.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012982 |  | PASS | step 1: test_data/TD-TC-012982.step1.purchase.json; step 2: test_data/TD-TC-012982.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012983 |  | PASS | step 1: test_data/TD-TC-012983.step1.purchase.json; step 2: test_data/TD-TC-012983.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012984 |  | PASS | step 1: test_data/TD-TC-012984.step1.purchase.json; step 2: test_data/TD-TC-012984.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012985 |  | PASS | step 1: test_data/TD-TC-012985.step1.purchase.json; step 2: test_data/TD-TC-012985.step2.timeout-reversal.json; step 3: test_data/TD-TC-012985.step3.timeout-reversal.json; step 4: test_data/TD-TC-012985.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012986 |  | PASS | step 1: test_data/TD-TC-012986.step1.purchase.json; step 2: test_data/TD-TC-012986.step2.reversal.json; step 3: test_data/TD-TC-012986.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012987 |  | PASS | step 1: test_data/TD-TC-012987.step1.purchase.json; step 2: test_data/TD-TC-012987.step2.timeout-reversal.json; step 3: test_data/TD-TC-012987.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012988 |  | PASS | step 1: test_data/TD-TC-012988.step1.purchase.json; step 2: test_data/TD-TC-012988.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012991 |  | PASS | test_data/TD-TC-012991.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012992 |  | PASS | test_data/TD-TC-012992.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-012994 |  | PASS | test_data/TD-TC-012994.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012869 |  | PASS | test_data/TD-TC-012869.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012871 |  | PASS | test_data/TD-TC-012871.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012872 |  | PASS | test_data/TD-TC-012872.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012873 |  | PASS | test_data/TD-TC-012873.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012875 |  | PASS | test_data/TD-TC-012875.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012876 |  | PASS | test_data/TD-TC-012876.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012880 |  | PASS | test_data/TD-TC-012880.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012881 |  | PASS | test_data/TD-TC-012881.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012882 |  | PASS | test_data/TD-TC-012882.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012883 |  | PASS | test_data/TD-TC-012883.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012884 |  | PASS | test_data/TD-TC-012884.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012885 |  | PASS | test_data/TD-TC-012885.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012886 |  | PASS | step 1: test_data/TD-TC-012886.step1.purchase.json; step 2: test_data/TD-TC-012886.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012887 |  | PASS | step 1: test_data/TD-TC-012887.step1.purchase.json; step 2: test_data/TD-TC-012887.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012888 |  | PASS | step 1: test_data/TD-TC-012888.step1.purchase.json; step 2: test_data/TD-TC-012888.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012889 |  | PASS | step 1: test_data/TD-TC-012889.step1.purchase.json; step 2: test_data/TD-TC-012889.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012890 |  | PASS | step 1: test_data/TD-TC-012890.step1.purchase.json; step 2: test_data/TD-TC-012890.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012891 |  | PASS | step 1: test_data/TD-TC-012891.step1.purchase.json; step 2: test_data/TD-TC-012891.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012892 |  | PASS | step 1: test_data/TD-TC-012892.step1.purchase.json; step 2: test_data/TD-TC-012892.step2.timeout-reversal.json; step 3: test_data/TD-TC-012892.step3.timeout-reversal.json; step 4: test_data/TD-TC-012892.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012893 |  | PASS | step 1: test_data/TD-TC-012893.step1.purchase.json; step 2: test_data/TD-TC-012893.step2.reversal.json; step 3: test_data/TD-TC-012893.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012894 |  | PASS | step 1: test_data/TD-TC-012894.step1.purchase.json; step 2: test_data/TD-TC-012894.step2.timeout-reversal.json; step 3: test_data/TD-TC-012894.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012895 |  | PASS | step 1: test_data/TD-TC-012895.step1.purchase.json; step 2: test_data/TD-TC-012895.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012899 |  | PASS | test_data/TD-TC-012899.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012901 |  | PASS | test_data/TD-TC-012901.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012902 |  | PASS | test_data/TD-TC-012902.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE | business_scenario | request | TC-012903 |  | PASS | test_data/TD-TC-012903.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL | business_scenario | request | TC-012934 |  | PASS | test_data/TD-TC-012934.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL | business_scenario | request | TC-012936 |  | PASS | test_data/TD-TC-012936.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL | business_scenario | request | TC-012937 |  | PASS | test_data/TD-TC-012937.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL | business_scenario | request | TC-012938 |  | PASS | test_data/TD-TC-012938.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL | business_scenario | request | TC-012940 |  | PASS | test_data/TD-TC-012940.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL | business_scenario | request | TC-012941 |  | PASS | test_data/TD-TC-012941.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL | business_scenario | request | TC-012945 |  | PASS | test_data/TD-TC-012945.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL | business_scenario | request | TC-012946 |  | PASS | test_data/TD-TC-012946.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL | business_scenario | request | TC-012947 |  | PASS | test_data/TD-TC-012947.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL | business_scenario | request | TC-012948 |  | PASS | test_data/TD-TC-012948.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL | business_scenario | request | TC-012949 |  | PASS | step 1: test_data/TD-TC-012949.step1.purchase.json; step 2: test_data/TD-TC-012949.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL | business_scenario | request | TC-012950 |  | PASS | step 1: test_data/TD-TC-012950.step1.purchase.json; step 2: test_data/TD-TC-012950.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL | business_scenario | request | TC-012951 |  | PASS | step 1: test_data/TD-TC-012951.step1.purchase.json; step 2: test_data/TD-TC-012951.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL | business_scenario | request | TC-012952 |  | PASS | step 1: test_data/TD-TC-012952.step1.purchase.json; step 2: test_data/TD-TC-012952.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL | business_scenario | request | TC-012953 |  | PASS | step 1: test_data/TD-TC-012953.step1.purchase.json; step 2: test_data/TD-TC-012953.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL | business_scenario | request | TC-012954 |  | PASS | step 1: test_data/TD-TC-012954.step1.purchase.json; step 2: test_data/TD-TC-012954.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL | business_scenario | request | TC-012955 |  | PASS | step 1: test_data/TD-TC-012955.step1.purchase.json; step 2: test_data/TD-TC-012955.step2.timeout-reversal.json; step 3: test_data/TD-TC-012955.step3.timeout-reversal.json; step 4: test_data/TD-TC-012955.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL | business_scenario | request | TC-012956 |  | PASS | step 1: test_data/TD-TC-012956.step1.purchase.json; step 2: test_data/TD-TC-012956.step2.reversal.json; step 3: test_data/TD-TC-012956.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL | business_scenario | request | TC-012957 |  | PASS | step 1: test_data/TD-TC-012957.step1.purchase.json; step 2: test_data/TD-TC-012957.step2.timeout-reversal.json; step 3: test_data/TD-TC-012957.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL | business_scenario | request | TC-012958 |  | PASS | step 1: test_data/TD-TC-012958.step1.purchase.json; step 2: test_data/TD-TC-012958.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL | business_scenario | request | TC-012961 |  | PASS | test_data/TD-TC-012961.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL | business_scenario | request | TC-012962 |  | PASS | test_data/TD-TC-012962.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL | business_scenario | request | TC-012964 |  | PASS | test_data/TD-TC-012964.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013142 |  | PASS | test_data/TD-TC-013142.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013143 |  | PASS | step 1: test_data/TD-TC-013143.step1.return.json; step 2: test_data/TD-TC-013143.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013144 |  | PASS | step 1: test_data/TD-TC-013144.step1.return.json; step 2: test_data/TD-TC-013144.step2.void-return.json; step 3: test_data/TD-TC-013144.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013145 |  | PASS | step 1: test_data/TD-TC-013145.step1.return.json; step 2: test_data/TD-TC-013145.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-013146 |  | PASS | test_data/TD-TC-013146.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-013157 |  | PASS | test_data/TD-TC-013157.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-013158 |  | PASS | step 1: test_data/TD-TC-013158.step1.return.json; step 2: test_data/TD-TC-013158.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-013159 |  | PASS | step 1: test_data/TD-TC-013159.step1.return.json; step 2: test_data/TD-TC-013159.step2.void-return.json; step 3: test_data/TD-TC-013159.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-013160 |  | PASS | step 1: test_data/TD-TC-013160.step1.return.json; step 2: test_data/TD-TC-013160.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-013161 |  | PASS | test_data/TD-TC-013161.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACT | business_scenario | request | TC-013125 |  | PASS | test_data/TD-TC-013125.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACT | business_scenario | request | TC-013126 |  | PASS | step 1: test_data/TD-TC-013126.step1.return.json; step 2: test_data/TD-TC-013126.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACT | business_scenario | request | TC-013127 |  | PASS | step 1: test_data/TD-TC-013127.step1.return.json; step 2: test_data/TD-TC-013127.step2.void-return.json; step 3: test_data/TD-TC-013127.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACT | business_scenario | request | TC-013128 |  | PASS | step 1: test_data/TD-TC-013128.step1.return.json; step 2: test_data/TD-TC-013128.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACT | business_scenario | request | TC-013129 |  | PASS | test_data/TD-TC-013129.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACT | business_scenario | request | TC-013180 |  | PASS | test_data/TD-TC-013180.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACT | business_scenario | request | TC-013181 |  | PASS | test_data/TD-TC-013181.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACT | business_scenario | request | TC-013184 |  | PASS | test_data/TD-TC-013184.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-013131 |  | PASS | test_data/TD-TC-013131.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-013132 |  | PASS | step 1: test_data/TD-TC-013132.step1.return.json; step 2: test_data/TD-TC-013132.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-013133 |  | PASS | step 1: test_data/TD-TC-013133.step1.return.json; step 2: test_data/TD-TC-013133.step2.void-return.json; step 3: test_data/TD-TC-013133.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-013134 |  | PASS | step 1: test_data/TD-TC-013134.step1.return.json; step 2: test_data/TD-TC-013134.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-013135 |  | PASS | test_data/TD-TC-013135.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_FALLBACK | business_scenario | request | TC-013152 |  | PASS | test_data/TD-TC-013152.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_FALLBACK | business_scenario | request | TC-013153 |  | PASS | step 1: test_data/TD-TC-013153.step1.return.json; step 2: test_data/TD-TC-013153.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_FALLBACK | business_scenario | request | TC-013154 |  | PASS | step 1: test_data/TD-TC-013154.step1.return.json; step 2: test_data/TD-TC-013154.step2.void-return.json; step 3: test_data/TD-TC-013154.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_FALLBACK | business_scenario | request | TC-013155 |  | PASS | step 1: test_data/TD-TC-013155.step1.return.json; step 2: test_data/TD-TC-013155.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_FALLBACK | business_scenario | request | TC-013156 |  | PASS | test_data/TD-TC-013156.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MAGSTRIPE | business_scenario | request | TC-013137 |  | PASS | test_data/TD-TC-013137.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MAGSTRIPE | business_scenario | request | TC-013138 |  | PASS | step 1: test_data/TD-TC-013138.step1.return.json; step 2: test_data/TD-TC-013138.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MAGSTRIPE | business_scenario | request | TC-013139 |  | PASS | step 1: test_data/TD-TC-013139.step1.return.json; step 2: test_data/TD-TC-013139.step2.void-return.json; step 3: test_data/TD-TC-013139.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MAGSTRIPE | business_scenario | request | TC-013140 |  | PASS | step 1: test_data/TD-TC-013140.step1.return.json; step 2: test_data/TD-TC-013140.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MANUAL | business_scenario | request | TC-013147 |  | PASS | test_data/TD-TC-013147.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MANUAL | business_scenario | request | TC-013148 |  | PASS | step 1: test_data/TD-TC-013148.step1.return.json; step 2: test_data/TD-TC-013148.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MANUAL | business_scenario | request | TC-013149 |  | PASS | step 1: test_data/TD-TC-013149.step1.return.json; step 2: test_data/TD-TC-013149.step2.void-return.json; step 3: test_data/TD-TC-013149.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MANUAL | business_scenario | request | TC-013150 |  | PASS | step 1: test_data/TD-TC-013150.step1.return.json; step 2: test_data/TD-TC-013150.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MANUAL | business_scenario | request | TC-013151 |  | PASS | test_data/TD-TC-013151.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-158DD32A | BUYPASS ATL105 Car Care Proprietary | TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-158DD32A — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Car Care Proprietary
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013167** — BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Magnetic Stripe — TC-013167 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013167.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A061` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013168** — BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Magnetic Stripe — TC-013168 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013168.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-013168.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013168.step2.totals.json`
  - **TC-013169** — BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Magnetic Stripe — TC-013169 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013169.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A061` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE** — BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013176** — BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Mobile Commerce Device — TC-013176 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013176.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A061` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013177** — BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Mobile Commerce Device — TC-013177 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013177.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-013177.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013177.step2.totals.json`
  - **TC-013178** — BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Mobile Commerce Device — TC-013178 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013178.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A061` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-EMV_FALLBACK** — BUYPASS ATL105 Car Care Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013173** — BUYPASS ATL105 Car Care Proprietary Account Verification – Chip Fallback — TC-013173 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013173.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A061` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013174** — BUYPASS ATL105 Car Care Proprietary Account Verification – Chip Fallback — TC-013174 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013174.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-013174.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013174.step2.totals.json`
  - **TC-013175** — BUYPASS ATL105 Car Care Proprietary Account Verification – Chip Fallback — TC-013175 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013175.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A061` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-MAGSTRIPE** — BUYPASS ATL105 Car Care Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013162** — BUYPASS ATL105 Car Care Proprietary Account Verification – Magnetic Stripe — TC-013162 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013162.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A061` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013163** — BUYPASS ATL105 Car Care Proprietary Account Verification – Magnetic Stripe — TC-013163 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013163.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-013163.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013163.step2.totals.json`
  - **TC-013164** — BUYPASS ATL105 Car Care Proprietary Account Verification – Magnetic Stripe — TC-013164 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013164.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A061` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013165** — BUYPASS ATL105 Car Care Proprietary Account Verification – Magnetic Stripe — TC-013165 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013165.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A061` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013166** — BUYPASS ATL105 Car Care Proprietary Account Verification – Magnetic Stripe — TC-013166 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013166.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A061` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-MANUAL** — BUYPASS ATL105 Car Care Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013170** — BUYPASS ATL105 Car Care Proprietary Account Verification – Manual / Keyed — TC-013170 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013170.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A061` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-013171** — BUYPASS ATL105 Car Care Proprietary Account Verification – Manual / Keyed — TC-013171 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013171.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-013171.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013171.step2.totals.json`
  - **TC-013172** — BUYPASS ATL105 Car Care Proprietary Account Verification – Manual / Keyed — TC-013172 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013172.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A061` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-MANUAL@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-MANUAL@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013072** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe — TC-013072 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013072.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013073** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe — TC-013073 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013073.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013073.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013073.step2.completion.json`
  - **TC-013074** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe — TC-013074 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013074.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013074.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013074.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-013074.step3.reversal.json`
  - **TC-013075** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe — TC-013075 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013075.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013075.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013075.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013075.step3.timeout-reversal.json`
  - **TC-013076** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe — TC-013076 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013076.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013076.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013076.step2.completion.json`
  - **TC-013077** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe — TC-013077 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013077.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013077.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013077.step2.completion.json`
  - **TC-013078** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe — TC-013078 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013078.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013078.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013078.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013078.step3.totals.json`
  - **TC-013079** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe — TC-013079 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013079.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013079.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013079.step2.totals.json`
  - **TC-013080** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe — TC-013080 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013080.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013080.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013080.step2.completion.json`
  - **TC-013081** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe — TC-013081 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013081.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013102** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-013102 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013102.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013103** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-013103 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013103.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013103.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013103.step2.completion.json`
  - **TC-013104** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-013104 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013104.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013104.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013104.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-013104.step3.reversal.json`
  - **TC-013105** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-013105 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013105.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013105.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013105.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013105.step3.timeout-reversal.json`
  - **TC-013106** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-013106 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013106.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013106.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013106.step2.completion.json`
  - **TC-013107** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-013107 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013107.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013107.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013107.step2.completion.json`
  - **TC-013108** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-013108 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013108.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013108.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013108.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013108.step3.totals.json`
  - **TC-013109** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-013109 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013109.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013109.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013109.step2.totals.json`
  - **TC-013110** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-013110 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013110.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013110.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013110.step2.completion.json`
  - **TC-013111** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-013111 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013111.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013036** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip — TC-013036 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013036.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013037** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip — TC-013037 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013037.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013037.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013037.step2.completion.json`
  - **TC-013038** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip — TC-013038 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013038.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013038.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013038.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-013038.step3.reversal.json`
  - **TC-013039** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip — TC-013039 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013039.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013039.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013039.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013039.step3.timeout-reversal.json`
  - **TC-013040** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip — TC-013040 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013040.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013040.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013040.step2.completion.json`
  - **TC-013041** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip — TC-013041 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013041.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013041.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013041.step2.completion.json`
  - **TC-013042** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip — TC-013042 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013042.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013042.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013042.step2.completion.json`
  - **TC-013043** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip — TC-013043 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013043.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013043.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013043.step2.completion.json`
  - **TC-013044** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip — TC-013044 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013044.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013044.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013044.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013044.step3.totals.json`
  - **TC-013045** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip — TC-013045 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013045.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013045.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013045.step2.totals.json`
  - **TC-013046** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip — TC-013046 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013046.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013047** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip — TC-013047 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013047.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013047.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013047.step2.completion.json`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013049** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip — TC-013049 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013049.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013050** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip — TC-013050 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013050.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013050.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013050.step2.completion.json`
  - **TC-013051** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip — TC-013051 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013051.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013051.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013051.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-013051.step3.reversal.json`
  - **TC-013052** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip — TC-013052 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013052.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013052.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013052.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013052.step3.timeout-reversal.json`
  - **TC-013053** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip — TC-013053 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013053.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013053.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013053.step2.completion.json`
  - **TC-013054** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip — TC-013054 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013054.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013054.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013054.step2.completion.json`
  - **TC-013055** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip — TC-013055 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013055.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013055.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013055.step2.completion.json`
  - **TC-013056** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip — TC-013056 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013056.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013056.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013056.step2.completion.json`
  - **TC-013057** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip — TC-013057 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013057.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013057.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013057.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013057.step3.totals.json`
  - **TC-013058** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip — TC-013058 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013058.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013058.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013058.step2.totals.json`
  - **TC-013059** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip — TC-013059 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013059.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013060** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip — TC-013060 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013060.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013060.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013060.step2.completion.json`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013092** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback — TC-013092 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013092.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-013093** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback — TC-013093 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013093.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013093.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013093.step2.completion.json`
  - **TC-013094** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback — TC-013094 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013094.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013094.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013094.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-013094.step3.reversal.json`
  - **TC-013095** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback — TC-013095 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013095.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013095.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013095.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013095.step3.timeout-reversal.json`
  - **TC-013096** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback — TC-013096 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013096.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013096.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013096.step2.completion.json`
  - **TC-013097** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback — TC-013097 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013097.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013097.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013097.step2.completion.json`
  - **TC-013098** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback — TC-013098 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013098.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013098.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013098.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013098.step3.totals.json`
  - **TC-013099** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback — TC-013099 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013099.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013099.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013099.step2.totals.json`
  - **TC-013100** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback — TC-013100 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013100.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013100.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013100.step2.completion.json`
  - **TC-013101** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback — TC-013101 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013101.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013062** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe — TC-013062 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013062.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013063** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe — TC-013063 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013063.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013063.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013063.step2.completion.json`
  - **TC-013064** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe — TC-013064 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013064.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013064.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013064.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-013064.step3.reversal.json`
  - **TC-013065** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe — TC-013065 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013065.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013065.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013065.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013065.step3.timeout-reversal.json`
  - **TC-013066** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe — TC-013066 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013066.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013066.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013066.step2.completion.json`
  - **TC-013067** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe — TC-013067 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013067.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013067.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013067.step2.completion.json`
  - **TC-013068** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe — TC-013068 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013068.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013068.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013068.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013068.step3.totals.json`
  - **TC-013069** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe — TC-013069 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013069.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013069.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013069.step2.totals.json`
  - **TC-013070** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe — TC-013070 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013070.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013070.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013070.step2.completion.json`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MANUAL** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013082** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed — TC-013082 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013082.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-013083** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed — TC-013083 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013083.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013083.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013083.step2.completion.json`
  - **TC-013084** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed — TC-013084 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013084.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013084.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013084.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-013084.step3.reversal.json`
  - **TC-013085** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed — TC-013085 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013085.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013085.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013085.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013085.step3.timeout-reversal.json`
  - **TC-013086** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed — TC-013086 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013086.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013086.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013086.step2.completion.json`
  - **TC-013087** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed — TC-013087 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013087.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013087.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013087.step2.completion.json`
  - **TC-013088** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed — TC-013088 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013088.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013088.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013088.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013088.step3.totals.json`
  - **TC-013089** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed — TC-013089 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013089.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013089.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013089.step2.totals.json`
  - **TC-013090** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed — TC-013090 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013090.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-013090.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-013090.step2.completion.json`
  - **TC-013091** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed — TC-013091 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013091.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-MOTO_AUTH_ONLY-MANUAL** — BUYPASS ATL105 Car Care Proprietary Mail/Phone Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013112** — BUYPASS ATL105 Car Care Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-013112 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013112.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-013113** — BUYPASS ATL105 Car Care Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-013113 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013113.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-013113.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-013113.step2.completion.json`
  - **TC-013114** — BUYPASS ATL105 Car Care Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-013114 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013114.step1.moto-auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-013114.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-013114.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013114.step3.totals.json`
  - **TC-013115** — BUYPASS ATL105 Car Care Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-013115 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013115.step1.moto-auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-013115.step1.moto-auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013115.step2.totals.json`
  - **TC-013116** — BUYPASS ATL105 Car Care Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-013116 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013116.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-013116.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-013116.step2.completion.json`
  - **TC-013117** — BUYPASS ATL105 Car Care Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-013117 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013117.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-013118** — BUYPASS ATL105 Car Care Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-013118 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013118.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-013119** — BUYPASS ATL105 Car Care Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-013119 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013119.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013120** — BUYPASS ATL105 Car Care Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-013120 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013120.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013121** — BUYPASS ATL105 Car Care Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-013121 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013121.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013122** — BUYPASS ATL105 Car Care Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-013122 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013122.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013123** — BUYPASS ATL105 Car Care Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-013123 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013123.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-013124** — BUYPASS ATL105 Car Care Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-013124 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013124.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CAR_CARE-MOTO_PURCHASE-MANUAL** — BUYPASS ATL105 Car Care Proprietary Mail/Phone Purchase – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013026** — BUYPASS ATL105 Car Care Proprietary Mail/Phone Purchase – Manual / Keyed — TC-013026 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013026.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-013027** — BUYPASS ATL105 Car Care Proprietary Mail/Phone Purchase – Manual / Keyed — TC-013027 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013027.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-013027.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-013027.step2.moto-reversal.json`
  - **TC-013028** — BUYPASS ATL105 Car Care Proprietary Mail/Phone Purchase – Manual / Keyed — TC-013028 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013028.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-013028.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013028.step2.timeout-reversal.json`
  - **TC-013029** — BUYPASS ATL105 Car Care Proprietary Mail/Phone Purchase – Manual / Keyed — TC-013029 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013029.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-013029.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013029.step2.timeout-reversal.json`
  - **TC-013030** — BUYPASS ATL105 Car Care Proprietary Mail/Phone Purchase – Manual / Keyed — TC-013030 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013030.step1.moto-purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-013030.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013030.step2.timeout-reversal.json`
    - Step 3 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-013030.step3.moto-purchase.json`
  - **TC-013031** — BUYPASS ATL105 Car Care Proprietary Mail/Phone Purchase – Manual / Keyed — TC-013031 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013031.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-013031.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-013031.step2.moto-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013031.step3.totals.json`
  - **TC-013032** — BUYPASS ATL105 Car Care Proprietary Mail/Phone Purchase – Manual / Keyed — TC-013032 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013032.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-013032.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013032.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013032.step3.totals.json`
  - **TC-013033** — BUYPASS ATL105 Car Care Proprietary Mail/Phone Purchase – Manual / Keyed — TC-013033 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013033.step1.moto-purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-013033.step1.moto-purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013033.step2.totals.json`
  - **TC-013034** — BUYPASS ATL105 Car Care Proprietary Mail/Phone Purchase – Manual / Keyed — TC-013034 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013034.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-013035** — BUYPASS ATL105 Car Care Proprietary Mail/Phone Purchase – Manual / Keyed — TC-013035 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013035.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012904** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012904 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012904.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012906** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012906 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012906.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012907** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012907 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012907.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012908** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012908 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012908.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012910** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012910 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012910.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012911** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012911 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012911.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012915** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012915 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012915.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012916** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012916 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012916.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012917** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012917 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012917.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012918** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012918 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012918.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012918.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012918.step2.reversal.json`
  - **TC-012919** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012919 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012919.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012919.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012919.step2.timeout-reversal.json`
  - **TC-012920** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012920 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012920.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012920.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-012920.step2.void.json`
  - **TC-012921** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012921 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012921.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012921.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012921.step2.timeout-reversal.json`
  - **TC-012922** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012922 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012922.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012922.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-012922.step2.split-tender.json`
  - **TC-012923** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012923 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012923.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012923.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012923.step2.timeout-reversal.json`
  - **TC-012924** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012924 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012924.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012924.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012924.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012924.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012924.step4.timeout-reversal.json`
  - **TC-012925** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012925 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012925.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012925.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012925.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012925.step3.totals.json`
  - **TC-012926** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012926 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012926.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012926.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012926.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012926.step3.totals.json`
  - **TC-012927** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012927 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012927.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012927.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012927.step2.totals.json`
  - **TC-012930** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012930 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012930.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012931** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012931 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012931.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012933** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-012933 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012933.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012995** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012995 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012995.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012997** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012997 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012997.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012998** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012998 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012998.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012999** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-012999 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012999.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013001** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-013001 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013001.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013002** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-013002 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013002.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013006** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-013006 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013006.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013007** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-013007 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013007.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013008** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-013008 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013008.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013009** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-013009 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013009.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013010** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-013010 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013010.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013010.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-013010.step2.reversal.json`
  - **TC-013011** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-013011 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013011.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013011.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013011.step2.timeout-reversal.json`
  - **TC-013012** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-013012 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013012.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013012.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-013012.step2.void.json`
  - **TC-013013** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-013013 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013013.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013013.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013013.step2.timeout-reversal.json`
  - **TC-013014** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-013014 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013014.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013014.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-013014.step2.split-tender.json`
  - **TC-013015** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-013015 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013015.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013015.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013015.step2.timeout-reversal.json`
  - **TC-013016** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-013016 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013016.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013016.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013016.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013016.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013016.step4.timeout-reversal.json`
  - **TC-013017** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-013017 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013017.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013017.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-013017.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013017.step3.totals.json`
  - **TC-013018** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-013018 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013018.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013018.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-013018.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013018.step3.totals.json`
  - **TC-013019** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-013019 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013019.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-013019.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013019.step2.totals.json`
  - **TC-013022** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-013022 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013022.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013023** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-013023 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013023.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013025** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-013025 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013025.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012806** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip — TC-012806 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012806.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012808** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip — TC-012808 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012808.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012809** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip — TC-012809 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012809.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012810** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip — TC-012810 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012810.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012812** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip — TC-012812 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012812.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012813** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip — TC-012813 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012813.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012817** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip — TC-012817 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012817.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012818** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip — TC-012818 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012818.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012819** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip — TC-012819 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012819.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012820** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip — TC-012820 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012820.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012822** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip — TC-012822 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012822.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012822.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012822.step2.reversal.json`
  - **TC-012823** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip — TC-012823 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012823.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012823.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012823.step2.timeout-reversal.json`
  - **TC-012824** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip — TC-012824 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012824.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012824.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-012824.step2.void.json`
  - **TC-012825** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip — TC-012825 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012825.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012825.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012825.step2.timeout-reversal.json`
  - **TC-012826** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip — TC-012826 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012826.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012826.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-012826.step2.split-tender.json`
  - **TC-012827** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip — TC-012827 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012827.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012827.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012827.step2.timeout-reversal.json`
  - **TC-012828** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip — TC-012828 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012828.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012828.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012828.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012828.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012828.step4.timeout-reversal.json`
  - **TC-012829** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip — TC-012829 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012829.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012829.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012829.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012829.step3.totals.json`
  - **TC-012830** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip — TC-012830 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012830.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012830.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012830.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012830.step3.totals.json`
  - **TC-012831** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip — TC-012831 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012831.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012831.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012831.step2.totals.json`
  - **TC-012835** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip — TC-012835 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012835.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012837** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip — TC-012837 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012837.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013183** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip — TC-013183 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013183.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013185** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip — TC-013185 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013185.json` — 6 segments, 44 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012838** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip — TC-012838 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012838.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012840** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip — TC-012840 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012840.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012841** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip — TC-012841 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012841.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012842** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip — TC-012842 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012842.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012844** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip — TC-012844 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012844.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012845** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip — TC-012845 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012845.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012849** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip — TC-012849 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012849.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012850** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip — TC-012850 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012850.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012851** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip — TC-012851 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012851.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012853** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip — TC-012853 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012853.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012853.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012853.step2.reversal.json`
  - **TC-012854** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip — TC-012854 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012854.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012854.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012854.step2.timeout-reversal.json`
  - **TC-012855** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip — TC-012855 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012855.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012855.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-012855.step2.void.json`
  - **TC-012856** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip — TC-012856 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012856.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012856.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012856.step2.timeout-reversal.json`
  - **TC-012857** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip — TC-012857 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012857.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012857.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-012857.step2.split-tender.json`
  - **TC-012858** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip — TC-012858 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012858.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012858.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012858.step2.timeout-reversal.json`
  - **TC-012859** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip — TC-012859 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012859.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012859.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012859.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012859.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012859.step4.timeout-reversal.json`
  - **TC-012860** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip — TC-012860 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012860.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012860.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012860.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012860.step3.totals.json`
  - **TC-012861** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip — TC-012861 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012861.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012861.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012861.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012861.step3.totals.json`
  - **TC-012862** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip — TC-012862 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012862.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012862.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012862.step2.totals.json`
  - **TC-012866** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip — TC-012866 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012866.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012868** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip — TC-012868 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012868.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013182** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip — TC-013182 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013182.json` — 4 segments, 32 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 137` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012965** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback — TC-012965 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012965.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012967** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback — TC-012967 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012967.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012968** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback — TC-012968 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012968.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012969** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback — TC-012969 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012969.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012971** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback — TC-012971 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012971.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012972** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback — TC-012972 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012972.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012976** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback — TC-012976 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012976.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012977** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback — TC-012977 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012977.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012978** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback — TC-012978 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012978.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012979** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback — TC-012979 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012979.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012979.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012979.step2.reversal.json`
  - **TC-012980** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback — TC-012980 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012980.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012980.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012980.step2.timeout-reversal.json`
  - **TC-012981** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback — TC-012981 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012981.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012981.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-012981.step2.void.json`
  - **TC-012982** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback — TC-012982 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012982.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012982.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012982.step2.timeout-reversal.json`
  - **TC-012983** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback — TC-012983 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012983.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012983.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-012983.step2.split-tender.json`
  - **TC-012984** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback — TC-012984 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012984.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012984.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012984.step2.timeout-reversal.json`
  - **TC-012985** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback — TC-012985 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012985.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012985.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012985.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012985.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012985.step4.timeout-reversal.json`
  - **TC-012986** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback — TC-012986 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012986.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012986.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012986.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012986.step3.totals.json`
  - **TC-012987** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback — TC-012987 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012987.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012987.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012987.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012987.step3.totals.json`
  - **TC-012988** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback — TC-012988 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012988.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012988.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012988.step2.totals.json`
  - **TC-012991** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback — TC-012991 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012991.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012992** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback — TC-012992 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012992.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012994** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback — TC-012994 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012994.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012869** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012869 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012869.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012871** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012871 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012871.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012872** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012872 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012872.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012873** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012873 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012873.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012875** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012875 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012875.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012876** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012876 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012876.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012880** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012880 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012880.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012881** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012881 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012881.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012882** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012882 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012882.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012883** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012883 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012883.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012884** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012884 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012884.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012885** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012885 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012885.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012886** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012886 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012886.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012886.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012886.step2.reversal.json`
  - **TC-012887** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012887 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012887.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012887.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012887.step2.timeout-reversal.json`
  - **TC-012888** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012888 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012888.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012888.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-012888.step2.void.json`
  - **TC-012889** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012889 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012889.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012889.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012889.step2.timeout-reversal.json`
  - **TC-012890** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012890 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012890.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012890.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-012890.step2.split-tender.json`
  - **TC-012891** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012891 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012891.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012891.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012891.step2.timeout-reversal.json`
  - **TC-012892** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012892 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012892.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012892.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012892.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012892.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012892.step4.timeout-reversal.json`
  - **TC-012893** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012893 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012893.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012893.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012893.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012893.step3.totals.json`
  - **TC-012894** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012894 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012894.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012894.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012894.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012894.step3.totals.json`
  - **TC-012895** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012895 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012895.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012895.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012895.step2.totals.json`
  - **TC-012899** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012899 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012899.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012901** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012901 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012901.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012902** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012902 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012902.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-012903** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe — TC-012903 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012903.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-012934** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed — TC-012934 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012934.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012936** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed — TC-012936 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012936.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012937** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed — TC-012937 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012937.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012938** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed — TC-012938 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012938.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012940** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed — TC-012940 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012940.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012941** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed — TC-012941 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012941.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012945** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed — TC-012945 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012945.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012946** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed — TC-012946 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012946.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012947** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed — TC-012947 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012947.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012948** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed — TC-012948 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012948.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012949** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed — TC-012949 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012949.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012949.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012949.step2.reversal.json`
  - **TC-012950** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed — TC-012950 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012950.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012950.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012950.step2.timeout-reversal.json`
  - **TC-012951** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed — TC-012951 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012951.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012951.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-012951.step2.void.json`
  - **TC-012952** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed — TC-012952 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012952.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012952.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012952.step2.timeout-reversal.json`
  - **TC-012953** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed — TC-012953 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012953.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012953.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-012953.step2.split-tender.json`
  - **TC-012954** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed — TC-012954 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012954.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012954.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012954.step2.timeout-reversal.json`
  - **TC-012955** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed — TC-012955 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012955.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012955.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012955.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012955.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012955.step4.timeout-reversal.json`
  - **TC-012956** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed — TC-012956 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012956.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012956.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-012956.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012956.step3.totals.json`
  - **TC-012957** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed — TC-012957 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012957.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012957.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-012957.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-012957.step3.totals.json`
  - **TC-012958** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed — TC-012958 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012958.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-012958.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-012958.step2.totals.json`
  - **TC-012961** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed — TC-012961 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012961.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012962** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed — TC-012962 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012962.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-012964** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed — TC-012964 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-012964.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013142** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-013142 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013142.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013143** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-013143 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013143.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013143.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013143.step2.void-return.json`
  - **TC-013144** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-013144 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013144.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013144.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013144.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013144.step3.totals.json`
  - **TC-013145** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-013145 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013145.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013145.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013145.step2.totals.json`
  - **TC-013146** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-013146 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013146.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013157** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-013157 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013157.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013158** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-013158 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013158.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013158.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013158.step2.void-return.json`
  - **TC-013159** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-013159 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013159.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013159.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013159.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013159.step3.totals.json`
  - **TC-013160** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-013160 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013160.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013160.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013160.step2.totals.json`
  - **TC-013161** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-013161 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013161.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACT** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013125** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip — TC-013125 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013125.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013126** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip — TC-013126 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013126.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013126.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013126.step2.void-return.json`
  - **TC-013127** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip — TC-013127 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013127.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013127.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013127.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013127.step3.totals.json`
  - **TC-013128** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip — TC-013128 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013128.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013128.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013128.step2.totals.json`
  - **TC-013129** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip — TC-013129 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013129.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013180** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip — TC-013180 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013180.json` — 4 segments, 31 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7061` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-013181** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip — TC-013181 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013181.json` — 4 segments, 32 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7061` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
  - **TC-013184** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip — TC-013184 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013184.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAA#` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7061` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013131** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contactless Chip — TC-013131 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013131.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013132** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contactless Chip — TC-013132 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013132.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013132.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013132.step2.void-return.json`
  - **TC-013133** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contactless Chip — TC-013133 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013133.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013133.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013133.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013133.step3.totals.json`
  - **TC-013134** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contactless Chip — TC-013134 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013134.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013134.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013134.step2.totals.json`
  - **TC-013135** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contactless Chip — TC-013135 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013135.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_FALLBACK** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013152** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Chip Fallback — TC-013152 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013152.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-013153** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Chip Fallback — TC-013153 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013153.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013153.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013153.step2.void-return.json`
  - **TC-013154** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Chip Fallback — TC-013154 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013154.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013154.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013154.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013154.step3.totals.json`
  - **TC-013155** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Chip Fallback — TC-013155 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013155.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013155.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013155.step2.totals.json`
  - **TC-013156** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Chip Fallback — TC-013156 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013156.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MAGSTRIPE** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013137** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Magnetic Stripe — TC-013137 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013137.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7061` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-013138** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Magnetic Stripe — TC-013138 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013138.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013138.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013138.step2.void-return.json`
  - **TC-013139** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Magnetic Stripe — TC-013139 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013139.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013139.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013139.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013139.step3.totals.json`
  - **TC-013140** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Magnetic Stripe — TC-013140 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013140.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013140.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013140.step2.totals.json`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MANUAL** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-013147** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Manual / Keyed — TC-013147 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013147.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-013148** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Manual / Keyed — TC-013148 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013148.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013148.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013148.step2.void-return.json`
  - **TC-013149** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Manual / Keyed — TC-013149 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013149.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013149.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-013149.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-013149.step3.totals.json`
  - **TC-013150** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Manual / Keyed — TC-013150 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013150.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-013150.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-013150.step2.totals.json`
  - **TC-013151** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Manual / Keyed — TC-013151 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-013151.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7061` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-CAR_CARE-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Car Care Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
