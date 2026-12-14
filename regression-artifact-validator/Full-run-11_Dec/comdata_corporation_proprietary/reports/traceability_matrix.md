# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-80851e3955` · Filter `full-atl105` · Selection `{"network": ["COMDATA_CORPORATION"], "platform": ["BUYPASS"], "program": ["PROPRIETARY"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T15:30:29.165350+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T15:30:30.889175+00:00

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
| Total scenarios / test cases | 155 / 340 |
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
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024140 |  | PASS | test_data/TD-TC-024140.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024141 |  | PASS | test_data/TD-TC-024141.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024142 |  | PASS | step 1: test_data/TD-TC-024142.step1.account-verification.json; step 2: test_data/TD-TC-024142.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024143 |  | PASS | test_data/TD-TC-024143.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-024152 |  | PASS | test_data/TD-TC-024152.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-024153 |  | PASS | test_data/TD-TC-024153.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-024154 |  | PASS | step 1: test_data/TD-TC-024154.step1.account-verification.json; step 2: test_data/TD-TC-024154.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE | business_scenario | request | TC-024155 |  | PASS | test_data/TD-TC-024155.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-024148 |  | PASS | test_data/TD-TC-024148.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-024149 |  | PASS | test_data/TD-TC-024149.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-024150 |  | PASS | step 1: test_data/TD-TC-024150.step1.account-verification.json; step 2: test_data/TD-TC-024150.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-EMV_FALLBACK | business_scenario | request | TC-024151 |  | PASS | test_data/TD-TC-024151.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-024134 |  | PASS | test_data/TD-TC-024134.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-024135 |  | PASS | test_data/TD-TC-024135.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-024136 |  | PASS | step 1: test_data/TD-TC-024136.step1.account-verification.json; step 2: test_data/TD-TC-024136.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-024137 |  | PASS | test_data/TD-TC-024137.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-024138 |  | PASS | test_data/TD-TC-024138.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE | business_scenario | request | TC-024139 |  | PASS | test_data/TD-TC-024139.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-024144 |  | PASS | test_data/TD-TC-024144.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-024145 |  | PASS | test_data/TD-TC-024145.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-024146 |  | PASS | step 1: test_data/TD-TC-024146.step1.account-verification.json; step 2: test_data/TD-TC-024146.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-MANUAL | business_scenario | request | TC-024147 |  | PASS | test_data/TD-TC-024147.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024032 |  | PASS | test_data/TD-TC-024032.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024033 |  | PASS | test_data/TD-TC-024033.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024034 |  | PASS | step 1: test_data/TD-TC-024034.step1.auth-only.json; step 2: test_data/TD-TC-024034.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024035 |  | PASS | step 1: test_data/TD-TC-024035.step1.auth-only.json; step 2: test_data/TD-TC-024035.step2.completion.json; step 3: test_data/TD-TC-024035.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024036 |  | PASS | step 1: test_data/TD-TC-024036.step1.auth-only.json; step 2: test_data/TD-TC-024036.step2.completion.json; step 3: test_data/TD-TC-024036.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024037 |  | PASS | step 1: test_data/TD-TC-024037.step1.auth-only.json; step 2: test_data/TD-TC-024037.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024038 |  | PASS | step 1: test_data/TD-TC-024038.step1.auth-only.json; step 2: test_data/TD-TC-024038.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024039 |  | PASS | step 1: test_data/TD-TC-024039.step1.auth-only.json; step 2: test_data/TD-TC-024039.step2.completion.json; step 3: test_data/TD-TC-024039.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024040 |  | PASS | step 1: test_data/TD-TC-024040.step1.auth-only.json; step 2: test_data/TD-TC-024040.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024041 |  | PASS | step 1: test_data/TD-TC-024041.step1.auth-only.json; step 2: test_data/TD-TC-024041.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024042 |  | PASS | test_data/TD-TC-024042.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024065 |  | PASS | test_data/TD-TC-024065.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024066 |  | PASS | test_data/TD-TC-024066.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024067 |  | PASS | step 1: test_data/TD-TC-024067.step1.auth-only.json; step 2: test_data/TD-TC-024067.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024068 |  | PASS | step 1: test_data/TD-TC-024068.step1.auth-only.json; step 2: test_data/TD-TC-024068.step2.completion.json; step 3: test_data/TD-TC-024068.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024069 |  | PASS | step 1: test_data/TD-TC-024069.step1.auth-only.json; step 2: test_data/TD-TC-024069.step2.completion.json; step 3: test_data/TD-TC-024069.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024070 |  | PASS | step 1: test_data/TD-TC-024070.step1.auth-only.json; step 2: test_data/TD-TC-024070.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024071 |  | PASS | step 1: test_data/TD-TC-024071.step1.auth-only.json; step 2: test_data/TD-TC-024071.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024072 |  | PASS | step 1: test_data/TD-TC-024072.step1.auth-only.json; step 2: test_data/TD-TC-024072.step2.completion.json; step 3: test_data/TD-TC-024072.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024073 |  | PASS | step 1: test_data/TD-TC-024073.step1.auth-only.json; step 2: test_data/TD-TC-024073.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024074 |  | PASS | step 1: test_data/TD-TC-024074.step1.auth-only.json; step 2: test_data/TD-TC-024074.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-024075 |  | PASS | test_data/TD-TC-024075.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-023993 |  | PASS | test_data/TD-TC-023993.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-023994 |  | PASS | test_data/TD-TC-023994.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-023995 |  | PASS | step 1: test_data/TD-TC-023995.step1.auth-only.json; step 2: test_data/TD-TC-023995.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-023996 |  | PASS | step 1: test_data/TD-TC-023996.step1.auth-only.json; step 2: test_data/TD-TC-023996.step2.completion.json; step 3: test_data/TD-TC-023996.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-023997 |  | PASS | step 1: test_data/TD-TC-023997.step1.auth-only.json; step 2: test_data/TD-TC-023997.step2.completion.json; step 3: test_data/TD-TC-023997.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-023998 |  | PASS | step 1: test_data/TD-TC-023998.step1.auth-only.json; step 2: test_data/TD-TC-023998.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-023999 |  | PASS | step 1: test_data/TD-TC-023999.step1.auth-only.json; step 2: test_data/TD-TC-023999.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-024000 |  | PASS | step 1: test_data/TD-TC-024000.step1.auth-only.json; step 2: test_data/TD-TC-024000.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-024001 |  | PASS | step 1: test_data/TD-TC-024001.step1.auth-only.json; step 2: test_data/TD-TC-024001.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-024002 |  | PASS | step 1: test_data/TD-TC-024002.step1.auth-only.json; step 2: test_data/TD-TC-024002.step2.completion.json; step 3: test_data/TD-TC-024002.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-024003 |  | PASS | step 1: test_data/TD-TC-024003.step1.auth-only.json; step 2: test_data/TD-TC-024003.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-024004 |  | PASS | test_data/TD-TC-024004.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-024005 |  | PASS | step 1: test_data/TD-TC-024005.step1.auth-only.json; step 2: test_data/TD-TC-024005.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-024007 |  | PASS | test_data/TD-TC-024007.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-024008 |  | PASS | test_data/TD-TC-024008.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-024009 |  | PASS | step 1: test_data/TD-TC-024009.step1.auth-only.json; step 2: test_data/TD-TC-024009.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-024010 |  | PASS | step 1: test_data/TD-TC-024010.step1.auth-only.json; step 2: test_data/TD-TC-024010.step2.completion.json; step 3: test_data/TD-TC-024010.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-024011 |  | PASS | step 1: test_data/TD-TC-024011.step1.auth-only.json; step 2: test_data/TD-TC-024011.step2.completion.json; step 3: test_data/TD-TC-024011.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-024012 |  | PASS | step 1: test_data/TD-TC-024012.step1.auth-only.json; step 2: test_data/TD-TC-024012.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-024013 |  | PASS | step 1: test_data/TD-TC-024013.step1.auth-only.json; step 2: test_data/TD-TC-024013.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-024014 |  | PASS | step 1: test_data/TD-TC-024014.step1.auth-only.json; step 2: test_data/TD-TC-024014.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-024015 |  | PASS | step 1: test_data/TD-TC-024015.step1.auth-only.json; step 2: test_data/TD-TC-024015.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-024016 |  | PASS | step 1: test_data/TD-TC-024016.step1.auth-only.json; step 2: test_data/TD-TC-024016.step2.completion.json; step 3: test_data/TD-TC-024016.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-024017 |  | PASS | step 1: test_data/TD-TC-024017.step1.auth-only.json; step 2: test_data/TD-TC-024017.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-024018 |  | PASS | test_data/TD-TC-024018.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-024019 |  | PASS | step 1: test_data/TD-TC-024019.step1.auth-only.json; step 2: test_data/TD-TC-024019.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-024054 |  | PASS | test_data/TD-TC-024054.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-024055 |  | PASS | test_data/TD-TC-024055.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-024056 |  | PASS | step 1: test_data/TD-TC-024056.step1.auth-only.json; step 2: test_data/TD-TC-024056.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-024057 |  | PASS | step 1: test_data/TD-TC-024057.step1.auth-only.json; step 2: test_data/TD-TC-024057.step2.completion.json; step 3: test_data/TD-TC-024057.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-024058 |  | PASS | step 1: test_data/TD-TC-024058.step1.auth-only.json; step 2: test_data/TD-TC-024058.step2.completion.json; step 3: test_data/TD-TC-024058.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-024059 |  | PASS | step 1: test_data/TD-TC-024059.step1.auth-only.json; step 2: test_data/TD-TC-024059.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-024060 |  | PASS | step 1: test_data/TD-TC-024060.step1.auth-only.json; step 2: test_data/TD-TC-024060.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-024061 |  | PASS | step 1: test_data/TD-TC-024061.step1.auth-only.json; step 2: test_data/TD-TC-024061.step2.completion.json; step 3: test_data/TD-TC-024061.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-024062 |  | PASS | step 1: test_data/TD-TC-024062.step1.auth-only.json; step 2: test_data/TD-TC-024062.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-024063 |  | PASS | step 1: test_data/TD-TC-024063.step1.auth-only.json; step 2: test_data/TD-TC-024063.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-024064 |  | PASS | test_data/TD-TC-024064.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024021 |  | PASS | test_data/TD-TC-024021.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024022 |  | PASS | test_data/TD-TC-024022.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024023 |  | PASS | step 1: test_data/TD-TC-024023.step1.auth-only.json; step 2: test_data/TD-TC-024023.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024024 |  | PASS | step 1: test_data/TD-TC-024024.step1.auth-only.json; step 2: test_data/TD-TC-024024.step2.completion.json; step 3: test_data/TD-TC-024024.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024025 |  | PASS | step 1: test_data/TD-TC-024025.step1.auth-only.json; step 2: test_data/TD-TC-024025.step2.completion.json; step 3: test_data/TD-TC-024025.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024026 |  | PASS | step 1: test_data/TD-TC-024026.step1.auth-only.json; step 2: test_data/TD-TC-024026.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024027 |  | PASS | step 1: test_data/TD-TC-024027.step1.auth-only.json; step 2: test_data/TD-TC-024027.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024028 |  | PASS | step 1: test_data/TD-TC-024028.step1.auth-only.json; step 2: test_data/TD-TC-024028.step2.completion.json; step 3: test_data/TD-TC-024028.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024029 |  | PASS | step 1: test_data/TD-TC-024029.step1.auth-only.json; step 2: test_data/TD-TC-024029.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-024030 |  | PASS | step 1: test_data/TD-TC-024030.step1.auth-only.json; step 2: test_data/TD-TC-024030.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MANUAL | business_scenario | request | TC-024043 |  | PASS | test_data/TD-TC-024043.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MANUAL | business_scenario | request | TC-024044 |  | PASS | test_data/TD-TC-024044.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MANUAL | business_scenario | request | TC-024045 |  | PASS | step 1: test_data/TD-TC-024045.step1.auth-only.json; step 2: test_data/TD-TC-024045.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MANUAL | business_scenario | request | TC-024046 |  | PASS | step 1: test_data/TD-TC-024046.step1.auth-only.json; step 2: test_data/TD-TC-024046.step2.completion.json; step 3: test_data/TD-TC-024046.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MANUAL | business_scenario | request | TC-024047 |  | PASS | step 1: test_data/TD-TC-024047.step1.auth-only.json; step 2: test_data/TD-TC-024047.step2.completion.json; step 3: test_data/TD-TC-024047.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MANUAL | business_scenario | request | TC-024048 |  | PASS | step 1: test_data/TD-TC-024048.step1.auth-only.json; step 2: test_data/TD-TC-024048.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MANUAL | business_scenario | request | TC-024049 |  | PASS | step 1: test_data/TD-TC-024049.step1.auth-only.json; step 2: test_data/TD-TC-024049.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MANUAL | business_scenario | request | TC-024050 |  | PASS | step 1: test_data/TD-TC-024050.step1.auth-only.json; step 2: test_data/TD-TC-024050.step2.completion.json; step 3: test_data/TD-TC-024050.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MANUAL | business_scenario | request | TC-024051 |  | PASS | step 1: test_data/TD-TC-024051.step1.auth-only.json; step 2: test_data/TD-TC-024051.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MANUAL | business_scenario | request | TC-024052 |  | PASS | step 1: test_data/TD-TC-024052.step1.auth-only.json; step 2: test_data/TD-TC-024052.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MANUAL | business_scenario | request | TC-024053 |  | PASS | test_data/TD-TC-024053.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-024076 |  | PASS | test_data/TD-TC-024076.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-024077 |  | PASS | test_data/TD-TC-024077.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-024078 |  | PASS | step 1: test_data/TD-TC-024078.step1.moto-auth-only.json; step 2: test_data/TD-TC-024078.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-024079 |  | PASS | step 1: test_data/TD-TC-024079.step1.moto-auth-only.json; step 2: test_data/TD-TC-024079.step2.completion.json; step 3: test_data/TD-TC-024079.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-024080 |  | PASS | step 1: test_data/TD-TC-024080.step1.moto-auth-only.json; step 2: test_data/TD-TC-024080.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-024081 |  | PASS | step 1: test_data/TD-TC-024081.step1.moto-auth-only.json; step 2: test_data/TD-TC-024081.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-024082 |  | PASS | test_data/TD-TC-024082.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-024083 |  | PASS | test_data/TD-TC-024083.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-024084 |  | PASS | test_data/TD-TC-024084.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-024085 |  | PASS | test_data/TD-TC-024085.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-024086 |  | PASS | test_data/TD-TC-024086.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-024087 |  | PASS | test_data/TD-TC-024087.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-024088 |  | PASS | test_data/TD-TC-024088.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_AUTH_ONLY-MANUAL | business_scenario | request | TC-024089 |  | PASS | test_data/TD-TC-024089.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-023982 |  | PASS | test_data/TD-TC-023982.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-023983 |  | PASS | test_data/TD-TC-023983.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-023984 |  | PASS | step 1: test_data/TD-TC-023984.step1.moto-purchase.json; step 2: test_data/TD-TC-023984.step2.moto-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-023985 |  | PASS | step 1: test_data/TD-TC-023985.step1.moto-purchase.json; step 2: test_data/TD-TC-023985.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-023986 |  | PASS | step 1: test_data/TD-TC-023986.step1.moto-purchase.json; step 2: test_data/TD-TC-023986.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-023987 |  | PASS | step 1: test_data/TD-TC-023987.step1.moto-purchase.json; step 2: test_data/TD-TC-023987.step2.timeout-reversal.json; step 3: test_data/TD-TC-023987.step3.moto-purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-023988 |  | PASS | step 1: test_data/TD-TC-023988.step1.moto-purchase.json; step 2: test_data/TD-TC-023988.step2.moto-reversal.json; step 3: test_data/TD-TC-023988.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-023989 |  | PASS | step 1: test_data/TD-TC-023989.step1.moto-purchase.json; step 2: test_data/TD-TC-023989.step2.timeout-reversal.json; step 3: test_data/TD-TC-023989.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-023990 |  | PASS | step 1: test_data/TD-TC-023990.step1.moto-purchase.json; step 2: test_data/TD-TC-023990.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-023991 |  | PASS | test_data/TD-TC-023991.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_PURCHASE-MANUAL | business_scenario | request | TC-023992 |  | PASS | test_data/TD-TC-023992.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023856 |  | PASS | test_data/TD-TC-023856.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023857 |  | PASS | test_data/TD-TC-023857.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023859 |  | PASS | test_data/TD-TC-023859.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023860 |  | PASS | test_data/TD-TC-023860.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023861 |  | PASS | test_data/TD-TC-023861.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023863 |  | PASS | test_data/TD-TC-023863.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023864 |  | PASS | test_data/TD-TC-023864.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023868 |  | PASS | test_data/TD-TC-023868.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023869 |  | PASS | test_data/TD-TC-023869.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023870 |  | PASS | test_data/TD-TC-023870.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023871 |  | PASS | step 1: test_data/TD-TC-023871.step1.purchase.json; step 2: test_data/TD-TC-023871.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023872 |  | PASS | step 1: test_data/TD-TC-023872.step1.purchase.json; step 2: test_data/TD-TC-023872.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023873 |  | PASS | step 1: test_data/TD-TC-023873.step1.purchase.json; step 2: test_data/TD-TC-023873.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023874 |  | PASS | step 1: test_data/TD-TC-023874.step1.purchase.json; step 2: test_data/TD-TC-023874.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023875 |  | PASS | step 1: test_data/TD-TC-023875.step1.purchase.json; step 2: test_data/TD-TC-023875.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023876 |  | PASS | step 1: test_data/TD-TC-023876.step1.purchase.json; step 2: test_data/TD-TC-023876.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023877 |  | PASS | step 1: test_data/TD-TC-023877.step1.purchase.json; step 2: test_data/TD-TC-023877.step2.timeout-reversal.json; step 3: test_data/TD-TC-023877.step3.timeout-reversal.json; step 4: test_data/TD-TC-023877.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023878 |  | PASS | step 1: test_data/TD-TC-023878.step1.purchase.json; step 2: test_data/TD-TC-023878.step2.reversal.json; step 3: test_data/TD-TC-023878.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023879 |  | PASS | step 1: test_data/TD-TC-023879.step1.purchase.json; step 2: test_data/TD-TC-023879.step2.timeout-reversal.json; step 3: test_data/TD-TC-023879.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023880 |  | PASS | step 1: test_data/TD-TC-023880.step1.purchase.json; step 2: test_data/TD-TC-023880.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023883 |  | PASS | test_data/TD-TC-023883.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023884 |  | PASS | test_data/TD-TC-023884.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023886 |  | PASS | test_data/TD-TC-023886.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023950 |  | PASS | test_data/TD-TC-023950.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023951 |  | PASS | test_data/TD-TC-023951.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023953 |  | PASS | test_data/TD-TC-023953.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023954 |  | PASS | test_data/TD-TC-023954.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023955 |  | PASS | test_data/TD-TC-023955.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023957 |  | PASS | test_data/TD-TC-023957.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023958 |  | PASS | test_data/TD-TC-023958.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023962 |  | PASS | test_data/TD-TC-023962.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023963 |  | PASS | test_data/TD-TC-023963.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023964 |  | PASS | test_data/TD-TC-023964.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023965 |  | PASS | test_data/TD-TC-023965.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023966 |  | PASS | step 1: test_data/TD-TC-023966.step1.purchase.json; step 2: test_data/TD-TC-023966.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023967 |  | PASS | step 1: test_data/TD-TC-023967.step1.purchase.json; step 2: test_data/TD-TC-023967.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023968 |  | PASS | step 1: test_data/TD-TC-023968.step1.purchase.json; step 2: test_data/TD-TC-023968.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023969 |  | PASS | step 1: test_data/TD-TC-023969.step1.purchase.json; step 2: test_data/TD-TC-023969.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023970 |  | PASS | step 1: test_data/TD-TC-023970.step1.purchase.json; step 2: test_data/TD-TC-023970.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023971 |  | PASS | step 1: test_data/TD-TC-023971.step1.purchase.json; step 2: test_data/TD-TC-023971.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023972 |  | PASS | step 1: test_data/TD-TC-023972.step1.purchase.json; step 2: test_data/TD-TC-023972.step2.timeout-reversal.json; step 3: test_data/TD-TC-023972.step3.timeout-reversal.json; step 4: test_data/TD-TC-023972.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023973 |  | PASS | step 1: test_data/TD-TC-023973.step1.purchase.json; step 2: test_data/TD-TC-023973.step2.reversal.json; step 3: test_data/TD-TC-023973.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023974 |  | PASS | step 1: test_data/TD-TC-023974.step1.purchase.json; step 2: test_data/TD-TC-023974.step2.timeout-reversal.json; step 3: test_data/TD-TC-023974.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023975 |  | PASS | step 1: test_data/TD-TC-023975.step1.purchase.json; step 2: test_data/TD-TC-023975.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023978 |  | PASS | test_data/TD-TC-023978.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023979 |  | PASS | test_data/TD-TC-023979.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-023981 |  | PASS | test_data/TD-TC-023981.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023755 |  | PASS | test_data/TD-TC-023755.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023756 |  | PASS | test_data/TD-TC-023756.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023758 |  | PASS | test_data/TD-TC-023758.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023759 |  | PASS | test_data/TD-TC-023759.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023760 |  | PASS | test_data/TD-TC-023760.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023762 |  | PASS | test_data/TD-TC-023762.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023763 |  | PASS | test_data/TD-TC-023763.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023767 |  | PASS | test_data/TD-TC-023767.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023768 |  | PASS | test_data/TD-TC-023768.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023769 |  | PASS | test_data/TD-TC-023769.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023770 |  | PASS | test_data/TD-TC-023770.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023772 |  | PASS | step 1: test_data/TD-TC-023772.step1.purchase.json; step 2: test_data/TD-TC-023772.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023773 |  | PASS | step 1: test_data/TD-TC-023773.step1.purchase.json; step 2: test_data/TD-TC-023773.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023774 |  | PASS | step 1: test_data/TD-TC-023774.step1.purchase.json; step 2: test_data/TD-TC-023774.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023775 |  | PASS | step 1: test_data/TD-TC-023775.step1.purchase.json; step 2: test_data/TD-TC-023775.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023776 |  | PASS | step 1: test_data/TD-TC-023776.step1.purchase.json; step 2: test_data/TD-TC-023776.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023777 |  | PASS | step 1: test_data/TD-TC-023777.step1.purchase.json; step 2: test_data/TD-TC-023777.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023778 |  | PASS | step 1: test_data/TD-TC-023778.step1.purchase.json; step 2: test_data/TD-TC-023778.step2.timeout-reversal.json; step 3: test_data/TD-TC-023778.step3.timeout-reversal.json; step 4: test_data/TD-TC-023778.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023779 |  | PASS | step 1: test_data/TD-TC-023779.step1.purchase.json; step 2: test_data/TD-TC-023779.step2.reversal.json; step 3: test_data/TD-TC-023779.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023780 |  | PASS | step 1: test_data/TD-TC-023780.step1.purchase.json; step 2: test_data/TD-TC-023780.step2.timeout-reversal.json; step 3: test_data/TD-TC-023780.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023781 |  | PASS | step 1: test_data/TD-TC-023781.step1.purchase.json; step 2: test_data/TD-TC-023781.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023785 |  | PASS | test_data/TD-TC-023785.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-023787 |  | PASS | test_data/TD-TC-023787.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT | business_scenario | request | TC-024160 |  | PASS | test_data/TD-TC-024160.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request | TC-024162 |  | PASS | test_data/TD-TC-024162.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023788 |  | PASS | test_data/TD-TC-023788.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023789 |  | PASS | test_data/TD-TC-023789.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023791 |  | PASS | test_data/TD-TC-023791.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023792 |  | PASS | test_data/TD-TC-023792.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023793 |  | PASS | test_data/TD-TC-023793.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023795 |  | PASS | test_data/TD-TC-023795.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023796 |  | PASS | test_data/TD-TC-023796.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023800 |  | PASS | test_data/TD-TC-023800.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023801 |  | PASS | test_data/TD-TC-023801.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023802 |  | PASS | test_data/TD-TC-023802.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023804 |  | PASS | step 1: test_data/TD-TC-023804.step1.purchase.json; step 2: test_data/TD-TC-023804.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023805 |  | PASS | step 1: test_data/TD-TC-023805.step1.purchase.json; step 2: test_data/TD-TC-023805.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023806 |  | PASS | step 1: test_data/TD-TC-023806.step1.purchase.json; step 2: test_data/TD-TC-023806.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023807 |  | PASS | step 1: test_data/TD-TC-023807.step1.purchase.json; step 2: test_data/TD-TC-023807.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023808 |  | PASS | step 1: test_data/TD-TC-023808.step1.purchase.json; step 2: test_data/TD-TC-023808.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023809 |  | PASS | step 1: test_data/TD-TC-023809.step1.purchase.json; step 2: test_data/TD-TC-023809.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023810 |  | PASS | step 1: test_data/TD-TC-023810.step1.purchase.json; step 2: test_data/TD-TC-023810.step2.timeout-reversal.json; step 3: test_data/TD-TC-023810.step3.timeout-reversal.json; step 4: test_data/TD-TC-023810.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023811 |  | PASS | step 1: test_data/TD-TC-023811.step1.purchase.json; step 2: test_data/TD-TC-023811.step2.reversal.json; step 3: test_data/TD-TC-023811.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023812 |  | PASS | step 1: test_data/TD-TC-023812.step1.purchase.json; step 2: test_data/TD-TC-023812.step2.timeout-reversal.json; step 3: test_data/TD-TC-023812.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023813 |  | PASS | step 1: test_data/TD-TC-023813.step1.purchase.json; step 2: test_data/TD-TC-023813.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023817 |  | PASS | test_data/TD-TC-023817.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-023819 |  | PASS | test_data/TD-TC-023819.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-024159 |  | PASS | test_data/TD-TC-024159.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023919 |  | PASS | test_data/TD-TC-023919.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023920 |  | PASS | test_data/TD-TC-023920.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023922 |  | PASS | test_data/TD-TC-023922.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023923 |  | PASS | test_data/TD-TC-023923.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023924 |  | PASS | test_data/TD-TC-023924.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023926 |  | PASS | test_data/TD-TC-023926.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023927 |  | PASS | test_data/TD-TC-023927.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023931 |  | PASS | test_data/TD-TC-023931.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023932 |  | PASS | test_data/TD-TC-023932.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023933 |  | PASS | test_data/TD-TC-023933.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023934 |  | PASS | step 1: test_data/TD-TC-023934.step1.purchase.json; step 2: test_data/TD-TC-023934.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023935 |  | PASS | step 1: test_data/TD-TC-023935.step1.purchase.json; step 2: test_data/TD-TC-023935.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023936 |  | PASS | step 1: test_data/TD-TC-023936.step1.purchase.json; step 2: test_data/TD-TC-023936.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023937 |  | PASS | step 1: test_data/TD-TC-023937.step1.purchase.json; step 2: test_data/TD-TC-023937.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023938 |  | PASS | step 1: test_data/TD-TC-023938.step1.purchase.json; step 2: test_data/TD-TC-023938.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023939 |  | PASS | step 1: test_data/TD-TC-023939.step1.purchase.json; step 2: test_data/TD-TC-023939.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023940 |  | PASS | step 1: test_data/TD-TC-023940.step1.purchase.json; step 2: test_data/TD-TC-023940.step2.timeout-reversal.json; step 3: test_data/TD-TC-023940.step3.timeout-reversal.json; step 4: test_data/TD-TC-023940.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023941 |  | PASS | step 1: test_data/TD-TC-023941.step1.purchase.json; step 2: test_data/TD-TC-023941.step2.reversal.json; step 3: test_data/TD-TC-023941.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023942 |  | PASS | step 1: test_data/TD-TC-023942.step1.purchase.json; step 2: test_data/TD-TC-023942.step2.timeout-reversal.json; step 3: test_data/TD-TC-023942.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023943 |  | PASS | step 1: test_data/TD-TC-023943.step1.purchase.json; step 2: test_data/TD-TC-023943.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023946 |  | PASS | test_data/TD-TC-023946.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023947 |  | PASS | test_data/TD-TC-023947.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-023949 |  | PASS | test_data/TD-TC-023949.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023820 |  | PASS | test_data/TD-TC-023820.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023821 |  | PASS | test_data/TD-TC-023821.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023823 |  | PASS | test_data/TD-TC-023823.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023824 |  | PASS | test_data/TD-TC-023824.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023825 |  | PASS | test_data/TD-TC-023825.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023827 |  | PASS | test_data/TD-TC-023827.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023828 |  | PASS | test_data/TD-TC-023828.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023832 |  | PASS | test_data/TD-TC-023832.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023833 |  | PASS | test_data/TD-TC-023833.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023834 |  | PASS | test_data/TD-TC-023834.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023835 |  | PASS | test_data/TD-TC-023835.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023836 |  | PASS | test_data/TD-TC-023836.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023837 |  | PASS | test_data/TD-TC-023837.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023838 |  | PASS | step 1: test_data/TD-TC-023838.step1.purchase.json; step 2: test_data/TD-TC-023838.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023839 |  | PASS | step 1: test_data/TD-TC-023839.step1.purchase.json; step 2: test_data/TD-TC-023839.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023840 |  | PASS | step 1: test_data/TD-TC-023840.step1.purchase.json; step 2: test_data/TD-TC-023840.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023841 |  | PASS | step 1: test_data/TD-TC-023841.step1.purchase.json; step 2: test_data/TD-TC-023841.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023842 |  | PASS | step 1: test_data/TD-TC-023842.step1.purchase.json; step 2: test_data/TD-TC-023842.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023843 |  | PASS | step 1: test_data/TD-TC-023843.step1.purchase.json; step 2: test_data/TD-TC-023843.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023844 |  | PASS | step 1: test_data/TD-TC-023844.step1.purchase.json; step 2: test_data/TD-TC-023844.step2.timeout-reversal.json; step 3: test_data/TD-TC-023844.step3.timeout-reversal.json; step 4: test_data/TD-TC-023844.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023845 |  | PASS | step 1: test_data/TD-TC-023845.step1.purchase.json; step 2: test_data/TD-TC-023845.step2.reversal.json; step 3: test_data/TD-TC-023845.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023846 |  | PASS | step 1: test_data/TD-TC-023846.step1.purchase.json; step 2: test_data/TD-TC-023846.step2.timeout-reversal.json; step 3: test_data/TD-TC-023846.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023847 |  | PASS | step 1: test_data/TD-TC-023847.step1.purchase.json; step 2: test_data/TD-TC-023847.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023851 |  | PASS | test_data/TD-TC-023851.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023853 |  | PASS | test_data/TD-TC-023853.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023854 |  | PASS | test_data/TD-TC-023854.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE | business_scenario | request | TC-023855 |  | PASS | test_data/TD-TC-023855.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-023887 |  | PASS | test_data/TD-TC-023887.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-023888 |  | PASS | test_data/TD-TC-023888.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-023890 |  | PASS | test_data/TD-TC-023890.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-023891 |  | PASS | test_data/TD-TC-023891.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-023892 |  | PASS | test_data/TD-TC-023892.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-023894 |  | PASS | test_data/TD-TC-023894.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-023895 |  | PASS | test_data/TD-TC-023895.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-023899 |  | PASS | test_data/TD-TC-023899.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-023900 |  | PASS | test_data/TD-TC-023900.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-023901 |  | PASS | test_data/TD-TC-023901.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-023902 |  | PASS | test_data/TD-TC-023902.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-023903 |  | PASS | step 1: test_data/TD-TC-023903.step1.purchase.json; step 2: test_data/TD-TC-023903.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-023904 |  | PASS | step 1: test_data/TD-TC-023904.step1.purchase.json; step 2: test_data/TD-TC-023904.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-023905 |  | PASS | step 1: test_data/TD-TC-023905.step1.purchase.json; step 2: test_data/TD-TC-023905.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-023906 |  | PASS | step 1: test_data/TD-TC-023906.step1.purchase.json; step 2: test_data/TD-TC-023906.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-023907 |  | PASS | step 1: test_data/TD-TC-023907.step1.purchase.json; step 2: test_data/TD-TC-023907.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-023908 |  | PASS | step 1: test_data/TD-TC-023908.step1.purchase.json; step 2: test_data/TD-TC-023908.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-023909 |  | PASS | step 1: test_data/TD-TC-023909.step1.purchase.json; step 2: test_data/TD-TC-023909.step2.timeout-reversal.json; step 3: test_data/TD-TC-023909.step3.timeout-reversal.json; step 4: test_data/TD-TC-023909.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-023910 |  | PASS | step 1: test_data/TD-TC-023910.step1.purchase.json; step 2: test_data/TD-TC-023910.step2.reversal.json; step 3: test_data/TD-TC-023910.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-023911 |  | PASS | step 1: test_data/TD-TC-023911.step1.purchase.json; step 2: test_data/TD-TC-023911.step2.timeout-reversal.json; step 3: test_data/TD-TC-023911.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-023912 |  | PASS | step 1: test_data/TD-TC-023912.step1.purchase.json; step 2: test_data/TD-TC-023912.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-023915 |  | PASS | test_data/TD-TC-023915.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-023916 |  | PASS | test_data/TD-TC-023916.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL | business_scenario | request | TC-023918 |  | PASS | test_data/TD-TC-023918.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024110 |  | PASS | test_data/TD-TC-024110.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024111 |  | PASS | test_data/TD-TC-024111.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024112 |  | PASS | step 1: test_data/TD-TC-024112.step1.return.json; step 2: test_data/TD-TC-024112.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024113 |  | PASS | step 1: test_data/TD-TC-024113.step1.return.json; step 2: test_data/TD-TC-024113.step2.void-return.json; step 3: test_data/TD-TC-024113.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024114 |  | PASS | step 1: test_data/TD-TC-024114.step1.return.json; step 2: test_data/TD-TC-024114.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-024115 |  | PASS | test_data/TD-TC-024115.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-024128 |  | PASS | test_data/TD-TC-024128.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-024129 |  | PASS | test_data/TD-TC-024129.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-024130 |  | PASS | step 1: test_data/TD-TC-024130.step1.return.json; step 2: test_data/TD-TC-024130.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-024131 |  | PASS | step 1: test_data/TD-TC-024131.step1.return.json; step 2: test_data/TD-TC-024131.step2.void-return.json; step 3: test_data/TD-TC-024131.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-024132 |  | PASS | step 1: test_data/TD-TC-024132.step1.return.json; step 2: test_data/TD-TC-024132.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-024133 |  | PASS | test_data/TD-TC-024133.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACT | business_scenario | request | TC-024090 |  | PASS | test_data/TD-TC-024090.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACT | business_scenario | request | TC-024091 |  | PASS | test_data/TD-TC-024091.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACT | business_scenario | request | TC-024092 |  | PASS | step 1: test_data/TD-TC-024092.step1.return.json; step 2: test_data/TD-TC-024092.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACT | business_scenario | request | TC-024093 |  | PASS | step 1: test_data/TD-TC-024093.step1.return.json; step 2: test_data/TD-TC-024093.step2.void-return.json; step 3: test_data/TD-TC-024093.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACT | business_scenario | request | TC-024094 |  | PASS | step 1: test_data/TD-TC-024094.step1.return.json; step 2: test_data/TD-TC-024094.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACT | business_scenario | request | TC-024095 |  | PASS | test_data/TD-TC-024095.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACT | business_scenario | request | TC-024157 |  | PASS | test_data/TD-TC-024157.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACT | business_scenario | request | TC-024158 |  | PASS | test_data/TD-TC-024158.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACT | business_scenario | request | TC-024161 |  | PASS | test_data/TD-TC-024161.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-024097 |  | PASS | test_data/TD-TC-024097.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-024098 |  | PASS | test_data/TD-TC-024098.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-024099 |  | PASS | step 1: test_data/TD-TC-024099.step1.return.json; step 2: test_data/TD-TC-024099.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-024100 |  | PASS | step 1: test_data/TD-TC-024100.step1.return.json; step 2: test_data/TD-TC-024100.step2.void-return.json; step 3: test_data/TD-TC-024100.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-024101 |  | PASS | step 1: test_data/TD-TC-024101.step1.return.json; step 2: test_data/TD-TC-024101.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-024102 |  | PASS | test_data/TD-TC-024102.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_FALLBACK | business_scenario | request | TC-024122 |  | PASS | test_data/TD-TC-024122.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_FALLBACK | business_scenario | request | TC-024123 |  | PASS | test_data/TD-TC-024123.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_FALLBACK | business_scenario | request | TC-024124 |  | PASS | step 1: test_data/TD-TC-024124.step1.return.json; step 2: test_data/TD-TC-024124.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_FALLBACK | business_scenario | request | TC-024125 |  | PASS | step 1: test_data/TD-TC-024125.step1.return.json; step 2: test_data/TD-TC-024125.step2.void-return.json; step 3: test_data/TD-TC-024125.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_FALLBACK | business_scenario | request | TC-024126 |  | PASS | step 1: test_data/TD-TC-024126.step1.return.json; step 2: test_data/TD-TC-024126.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_FALLBACK | business_scenario | request | TC-024127 |  | PASS | test_data/TD-TC-024127.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MAGSTRIPE | business_scenario | request | TC-024104 |  | PASS | test_data/TD-TC-024104.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MAGSTRIPE | business_scenario | request | TC-024105 |  | PASS | test_data/TD-TC-024105.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MAGSTRIPE | business_scenario | request | TC-024106 |  | PASS | step 1: test_data/TD-TC-024106.step1.return.json; step 2: test_data/TD-TC-024106.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MAGSTRIPE | business_scenario | request | TC-024107 |  | PASS | step 1: test_data/TD-TC-024107.step1.return.json; step 2: test_data/TD-TC-024107.step2.void-return.json; step 3: test_data/TD-TC-024107.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MAGSTRIPE | business_scenario | request | TC-024108 |  | PASS | step 1: test_data/TD-TC-024108.step1.return.json; step 2: test_data/TD-TC-024108.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MANUAL | business_scenario | request | TC-024116 |  | PASS | test_data/TD-TC-024116.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MANUAL | business_scenario | request | TC-024117 |  | PASS | test_data/TD-TC-024117.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MANUAL | business_scenario | request | TC-024118 |  | PASS | step 1: test_data/TD-TC-024118.step1.return.json; step 2: test_data/TD-TC-024118.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MANUAL | business_scenario | request | TC-024119 |  | PASS | step 1: test_data/TD-TC-024119.step1.return.json; step 2: test_data/TD-TC-024119.step2.void-return.json; step 3: test_data/TD-TC-024119.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MANUAL | business_scenario | request | TC-024120 |  | PASS | step 1: test_data/TD-TC-024120.step1.return.json; step 2: test_data/TD-TC-024120.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MANUAL | business_scenario | request | TC-024121 |  | PASS | test_data/TD-TC-024121.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-06A8BFD2 | BUYPASS ATL105 Comdata Corporation Proprietary | TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-06A8BFD2 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Comdata Corporation Proprietary
Segment `UNMAPPED` · Source page 513 · Derivation `business_requirement`

- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024140** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Contactless Magnetic Stripe — TC-024140 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024140.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-024141** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Contactless Magnetic Stripe — TC-024141 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024141.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-024142** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Contactless Magnetic Stripe — TC-024142 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024142.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-024142.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024142.step2.totals.json`
  - **TC-024143** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Contactless Magnetic Stripe — TC-024143 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024143.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024152** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Contactless Mobile Commerce Device — TC-024152 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024152.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-024153** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Contactless Mobile Commerce Device — TC-024153 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024153.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-024154** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Contactless Mobile Commerce Device — TC-024154 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024154.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-024154.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024154.step2.totals.json`
  - **TC-024155** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Contactless Mobile Commerce Device — TC-024155 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024155.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-EMV_FALLBACK** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024148** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Chip Fallback — TC-024148 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024148.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-024149** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Chip Fallback — TC-024149 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024149.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-024150** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Chip Fallback — TC-024150 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024150.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-024150.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024150.step2.totals.json`
  - **TC-024151** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Chip Fallback — TC-024151 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024151.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024134** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Magnetic Stripe — TC-024134 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024134.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-024135** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Magnetic Stripe — TC-024135 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024135.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-024136** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Magnetic Stripe — TC-024136 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024136.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-024136.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024136.step2.totals.json`
  - **TC-024137** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Magnetic Stripe — TC-024137 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024137.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-024138** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Magnetic Stripe — TC-024138 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024138.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-024139** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Magnetic Stripe — TC-024139 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024139.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-MANUAL** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024144** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Manual / Keyed — TC-024144 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024144.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-024145** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Manual / Keyed — TC-024145 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024145.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A056` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-024146** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Manual / Keyed — TC-024146 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024146.step1.account-verification.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (account_verification, Account Verification): `test_data/TD-TC-024146.step1.account-verification.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024146.step2.totals.json`
  - **TC-024147** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Manual / Keyed — TC-024147 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024147.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A052` (spec_derived, pNone); `100.SegmentLength = 115` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-MANUAL@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-MANUAL@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-ACCOUNT_VERIFICATION-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Account Verification – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024032** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Magnetic Stripe — TC-024032 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024032.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024033** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Magnetic Stripe — TC-024033 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024033.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024034** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Magnetic Stripe — TC-024034 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024034.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024034.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024034.step2.completion.json`
  - **TC-024035** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Magnetic Stripe — TC-024035 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024035.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024035.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024035.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-024035.step3.reversal.json`
  - **TC-024036** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Magnetic Stripe — TC-024036 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024036.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024036.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024036.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024036.step3.timeout-reversal.json`
  - **TC-024037** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Magnetic Stripe — TC-024037 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024037.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024037.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024037.step2.completion.json`
  - **TC-024038** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Magnetic Stripe — TC-024038 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024038.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024038.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024038.step2.completion.json`
  - **TC-024039** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Magnetic Stripe — TC-024039 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024039.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024039.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024039.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024039.step3.totals.json`
  - **TC-024040** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Magnetic Stripe — TC-024040 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024040.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024040.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024040.step2.totals.json`
  - **TC-024041** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Magnetic Stripe — TC-024041 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024041.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024041.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024041.step2.completion.json`
  - **TC-024042** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Magnetic Stripe — TC-024042 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024042.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024065** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-024065 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024065.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024066** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-024066 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024066.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024067** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-024067 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024067.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024067.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024067.step2.completion.json`
  - **TC-024068** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-024068 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024068.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024068.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024068.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-024068.step3.reversal.json`
  - **TC-024069** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-024069 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024069.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024069.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024069.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024069.step3.timeout-reversal.json`
  - **TC-024070** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-024070 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024070.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024070.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024070.step2.completion.json`
  - **TC-024071** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-024071 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024071.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024071.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024071.step2.completion.json`
  - **TC-024072** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-024072 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024072.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024072.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024072.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024072.step3.totals.json`
  - **TC-024073** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-024073 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024073.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024073.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024073.step2.totals.json`
  - **TC-024074** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-024074 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024074.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024074.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024074.step2.completion.json`
  - **TC-024075** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device — TC-024075 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024075.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023993** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contact Chip — TC-023993 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023993.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023994** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contact Chip — TC-023994 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023994.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023995** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contact Chip — TC-023995 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023995.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023995.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023995.step2.completion.json`
  - **TC-023996** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contact Chip — TC-023996 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023996.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023996.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023996.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-023996.step3.reversal.json`
  - **TC-023997** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contact Chip — TC-023997 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023997.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023997.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023997.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023997.step3.timeout-reversal.json`
  - **TC-023998** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contact Chip — TC-023998 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023998.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023998.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023998.step2.completion.json`
  - **TC-023999** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contact Chip — TC-023999 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023999.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-023999.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-023999.step2.completion.json`
  - **TC-024000** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contact Chip — TC-024000 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024000.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024000.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024000.step2.completion.json`
  - **TC-024001** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contact Chip — TC-024001 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024001.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024001.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024001.step2.completion.json`
  - **TC-024002** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contact Chip — TC-024002 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024002.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024002.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024002.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024002.step3.totals.json`
  - **TC-024003** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contact Chip — TC-024003 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024003.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024003.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024003.step2.totals.json`
  - **TC-024004** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contact Chip — TC-024004 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024004.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024005** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contact Chip — TC-024005 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024005.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024005.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024005.step2.completion.json`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024007** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-024007 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024007.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024008** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-024008 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024008.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024009** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-024009 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024009.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024009.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024009.step2.completion.json`
  - **TC-024010** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-024010 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024010.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024010.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024010.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-024010.step3.reversal.json`
  - **TC-024011** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-024011 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024011.step1.auth-only.json` — 4 segments, 93 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024011.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024011.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024011.step3.timeout-reversal.json`
  - **TC-024012** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-024012 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024012.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024012.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024012.step2.completion.json`
  - **TC-024013** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-024013 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024013.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024013.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024013.step2.completion.json`
  - **TC-024014** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-024014 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024014.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024014.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024014.step2.completion.json`
  - **TC-024015** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-024015 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024015.step1.auth-only.json` — 4 segments, 69 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024015.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024015.step2.completion.json`
  - **TC-024016** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-024016 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024016.step1.auth-only.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024016.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024016.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024016.step3.totals.json`
  - **TC-024017** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-024017 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024017.step1.auth-only.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024017.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024017.step2.totals.json`
  - **TC-024018** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-024018 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024018.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024019** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contactless Chip — TC-024019 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024019.step1.auth-only.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024019.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024019.step2.completion.json`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024054** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Chip Fallback — TC-024054 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024054.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024055** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Chip Fallback — TC-024055 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024055.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024056** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Chip Fallback — TC-024056 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024056.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024056.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024056.step2.completion.json`
  - **TC-024057** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Chip Fallback — TC-024057 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024057.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024057.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024057.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-024057.step3.reversal.json`
  - **TC-024058** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Chip Fallback — TC-024058 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024058.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024058.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024058.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024058.step3.timeout-reversal.json`
  - **TC-024059** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Chip Fallback — TC-024059 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024059.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024059.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024059.step2.completion.json`
  - **TC-024060** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Chip Fallback — TC-024060 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024060.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024060.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024060.step2.completion.json`
  - **TC-024061** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Chip Fallback — TC-024061 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024061.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024061.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024061.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024061.step3.totals.json`
  - **TC-024062** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Chip Fallback — TC-024062 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024062.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024062.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024062.step2.totals.json`
  - **TC-024063** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Chip Fallback — TC-024063 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024063.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024063.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024063.step2.completion.json`
  - **TC-024064** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Chip Fallback — TC-024064 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024064.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024021** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Magnetic Stripe — TC-024021 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024021.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024022** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Magnetic Stripe — TC-024022 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024022.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024023** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Magnetic Stripe — TC-024023 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024023.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024023.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024023.step2.completion.json`
  - **TC-024024** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Magnetic Stripe — TC-024024 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024024.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024024.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024024.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-024024.step3.reversal.json`
  - **TC-024025** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Magnetic Stripe — TC-024025 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024025.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024025.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024025.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024025.step3.timeout-reversal.json`
  - **TC-024026** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Magnetic Stripe — TC-024026 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024026.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024026.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024026.step2.completion.json`
  - **TC-024027** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Magnetic Stripe — TC-024027 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024027.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024027.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024027.step2.completion.json`
  - **TC-024028** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Magnetic Stripe — TC-024028 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024028.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024028.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024028.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024028.step3.totals.json`
  - **TC-024029** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Magnetic Stripe — TC-024029 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024029.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024029.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024029.step2.totals.json`
  - **TC-024030** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Magnetic Stripe — TC-024030 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024030.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024030.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024030.step2.completion.json`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MANUAL** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024043** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Manual / Keyed — TC-024043 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024043.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024044** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Manual / Keyed — TC-024044 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024044.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024045** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Manual / Keyed — TC-024045 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024045.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024045.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024045.step2.completion.json`
  - **TC-024046** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Manual / Keyed — TC-024046 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024046.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024046.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024046.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-024046.step3.reversal.json`
  - **TC-024047** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Manual / Keyed — TC-024047 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024047.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024047.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024047.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-024047.step3.timeout-reversal.json`
  - **TC-024048** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Manual / Keyed — TC-024048 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024048.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024048.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024048.step2.completion.json`
  - **TC-024049** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Manual / Keyed — TC-024049 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024049.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024049.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024049.step2.completion.json`
  - **TC-024050** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Manual / Keyed — TC-024050 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024050.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024050.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024050.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024050.step3.totals.json`
  - **TC-024051** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Manual / Keyed — TC-024051 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024051.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024051.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024051.step2.totals.json`
  - **TC-024052** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Manual / Keyed — TC-024052 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024052.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-024052.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-024052.step2.completion.json`
  - **TC-024053** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Manual / Keyed — TC-024053 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024053.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_AUTH_ONLY-MANUAL** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024076** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-024076 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024076.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024077** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-024077 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024077.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024078** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-024078 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024078.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-024078.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-024078.step2.completion.json`
  - **TC-024079** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-024079 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024079.step1.moto-auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-024079.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-024079.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024079.step3.totals.json`
  - **TC-024080** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-024080 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024080.step1.moto-auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-024080.step1.moto-auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024080.step2.totals.json`
  - **TC-024081** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-024081 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024081.step1.moto-auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_auth_only, Mail/Phone Authorization Only): `test_data/TD-TC-024081.step1.moto-auth-only.json`
    - Step 2 (completion, Mail/Phone Purchase): `test_data/TD-TC-024081.step2.completion.json`
  - **TC-024082** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-024082 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024082.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024083** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-024083 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024083.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024084** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-024084 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024084.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024085** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-024085 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024085.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024086** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-024086 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024086.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024087** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-024087 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024087.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024088** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-024088 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024088.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024089** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Authorization Only – Manual / Keyed — TC-024089 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024089.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-MOTO_PURCHASE-MANUAL** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Purchase – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023982** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Purchase – Manual / Keyed — TC-023982 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023982.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023983** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Purchase – Manual / Keyed — TC-023983 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023983.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023984** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Purchase – Manual / Keyed — TC-023984 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023984.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-023984.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-023984.step2.moto-reversal.json`
  - **TC-023985** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Purchase – Manual / Keyed — TC-023985 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023985.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-023985.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023985.step2.timeout-reversal.json`
  - **TC-023986** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Purchase – Manual / Keyed — TC-023986 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023986.step1.moto-purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-023986.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023986.step2.timeout-reversal.json`
  - **TC-023987** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Purchase – Manual / Keyed — TC-023987 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023987.step1.moto-purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-023987.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023987.step2.timeout-reversal.json`
    - Step 3 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-023987.step3.moto-purchase.json`
  - **TC-023988** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Purchase – Manual / Keyed — TC-023988 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023988.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-023988.step1.moto-purchase.json`
    - Step 2 (moto_reversal, Mail/Phone Reversal): `test_data/TD-TC-023988.step2.moto-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023988.step3.totals.json`
  - **TC-023989** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Purchase – Manual / Keyed — TC-023989 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023989.step1.moto-purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-023989.step1.moto-purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023989.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023989.step3.totals.json`
  - **TC-023990** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Purchase – Manual / Keyed — TC-023990 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023990.step1.moto-purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (moto_purchase, Mail/Phone Purchase): `test_data/TD-TC-023990.step1.moto-purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023990.step2.totals.json`
  - **TC-023991** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Purchase – Manual / Keyed — TC-023991 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023991.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023992** — BUYPASS ATL105 Comdata Corporation Proprietary Mail/Phone Purchase – Manual / Keyed — TC-023992 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023992.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023856** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-023856 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023856.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023857** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-023857 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023857.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023859** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-023859 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023859.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023860** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-023860 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023860.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023861** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-023861 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023861.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023863** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-023863 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023863.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023864** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-023864 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023864.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023868** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-023868 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023868.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023869** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-023869 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023869.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023870** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-023870 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023870.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023871** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-023871 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023871.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023871.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023871.step2.reversal.json`
  - **TC-023872** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-023872 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023872.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023872.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023872.step2.timeout-reversal.json`
  - **TC-023873** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-023873 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023873.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023873.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-023873.step2.void.json`
  - **TC-023874** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-023874 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023874.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023874.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023874.step2.timeout-reversal.json`
  - **TC-023875** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-023875 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023875.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023875.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-023875.step2.split-tender.json`
  - **TC-023876** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-023876 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023876.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023876.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023876.step2.timeout-reversal.json`
  - **TC-023877** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-023877 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023877.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023877.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023877.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023877.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023877.step4.timeout-reversal.json`
  - **TC-023878** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-023878 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023878.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023878.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023878.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023878.step3.totals.json`
  - **TC-023879** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-023879 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023879.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023879.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023879.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023879.step3.totals.json`
  - **TC-023880** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-023880 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023880.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023880.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023880.step2.totals.json`
  - **TC-023883** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-023883 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023883.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023884** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-023884 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023884.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023886** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe — TC-023886 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023886.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023950** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-023950 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023950.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023951** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-023951 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023951.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023953** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-023953 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023953.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023954** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-023954 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023954.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023955** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-023955 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023955.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023957** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-023957 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023957.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023958** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-023958 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023958.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023962** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-023962 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023962.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023963** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-023963 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023963.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023964** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-023964 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023964.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023965** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-023965 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023965.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023966** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-023966 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023966.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023966.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023966.step2.reversal.json`
  - **TC-023967** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-023967 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023967.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023967.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023967.step2.timeout-reversal.json`
  - **TC-023968** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-023968 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023968.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023968.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-023968.step2.void.json`
  - **TC-023969** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-023969 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023969.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023969.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023969.step2.timeout-reversal.json`
  - **TC-023970** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-023970 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023970.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023970.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-023970.step2.split-tender.json`
  - **TC-023971** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-023971 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023971.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023971.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023971.step2.timeout-reversal.json`
  - **TC-023972** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-023972 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023972.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023972.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023972.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023972.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023972.step4.timeout-reversal.json`
  - **TC-023973** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-023973 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023973.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023973.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023973.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023973.step3.totals.json`
  - **TC-023974** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-023974 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023974.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023974.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023974.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023974.step3.totals.json`
  - **TC-023975** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-023975 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023975.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023975.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023975.step2.totals.json`
  - **TC-023978** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-023978 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023978.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023979** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-023979 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023979.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023981** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device — TC-023981 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023981.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023755** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-023755 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023755.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023756** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-023756 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023756.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023758** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-023758 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023758.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023759** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-023759 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023759.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023760** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-023760 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023760.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023762** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-023762 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023762.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023763** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-023763 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023763.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023767** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-023767 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023767.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023768** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-023768 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023768.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023769** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-023769 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023769.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023770** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-023770 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023770.json` — 4 segments, 42 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023772** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-023772 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023772.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023772.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023772.step2.reversal.json`
  - **TC-023773** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-023773 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023773.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023773.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023773.step2.timeout-reversal.json`
  - **TC-023774** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-023774 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023774.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023774.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-023774.step2.void.json`
  - **TC-023775** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-023775 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023775.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023775.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023775.step2.timeout-reversal.json`
  - **TC-023776** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-023776 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023776.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023776.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-023776.step2.split-tender.json`
  - **TC-023777** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-023777 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023777.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023777.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023777.step2.timeout-reversal.json`
  - **TC-023778** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-023778 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023778.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023778.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023778.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023778.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023778.step4.timeout-reversal.json`
  - **TC-023779** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-023779 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023779.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023779.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023779.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023779.step3.totals.json`
  - **TC-023780** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-023780 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023780.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023780.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023780.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023780.step3.totals.json`
  - **TC-023781** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-023781 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023781.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023781.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023781.step2.totals.json`
  - **TC-023785** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-023785 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023785.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023787** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-023787 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023787.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024160** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-024160 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024160.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024162** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip — TC-024162 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024162.json` — 5 segments, 35 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023788** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-023788 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023788.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023789** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-023789 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023789.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023791** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-023791 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023791.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023792** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-023792 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023792.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023793** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-023793 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023793.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023795** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-023795 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023795.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023796** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-023796 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023796.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023800** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-023800 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023800.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023801** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-023801 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023801.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023802** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-023802 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023802.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023804** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-023804 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023804.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023804.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023804.step2.reversal.json`
  - **TC-023805** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-023805 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023805.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023805.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023805.step2.timeout-reversal.json`
  - **TC-023806** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-023806 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023806.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023806.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-023806.step2.void.json`
  - **TC-023807** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-023807 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023807.step1.purchase.json` — 4 segments, 66 elements (24 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023807.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023807.step2.timeout-reversal.json`
  - **TC-023808** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-023808 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023808.step1.purchase.json` — 4 segments, 77 elements (28 provisional, 8 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023808.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-023808.step2.split-tender.json`
  - **TC-023809** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-023809 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023809.step1.purchase.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023809.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023809.step2.timeout-reversal.json`
  - **TC-023810** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-023810 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023810.step1.purchase.json` — 4 segments, 120 elements (41 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023810.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023810.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023810.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023810.step4.timeout-reversal.json`
  - **TC-023811** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-023811 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023811.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023811.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023811.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023811.step3.totals.json`
  - **TC-023812** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-023812 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023812.step1.purchase.json` — 5 segments, 80 elements (28 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023812.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023812.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023812.step3.totals.json`
  - **TC-023813** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-023813 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023813.step1.purchase.json` — 5 segments, 56 elements (19 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023813.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023813.step2.totals.json`
  - **TC-023817** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-023817 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023817.json` — 4 segments, 42 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023819** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-023819 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023819.json` — 4 segments, 42 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024159** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip — TC-024159 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024159.json` — 4 segments, 32 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 137` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023919** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback — TC-023919 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023919.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023920** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback — TC-023920 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023920.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023922** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback — TC-023922 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023922.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023923** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback — TC-023923 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023923.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023924** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback — TC-023924 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023924.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023926** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback — TC-023926 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023926.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023927** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback — TC-023927 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023927.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023931** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback — TC-023931 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023931.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023932** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback — TC-023932 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023932.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023933** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback — TC-023933 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023933.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023934** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback — TC-023934 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023934.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023934.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023934.step2.reversal.json`
  - **TC-023935** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback — TC-023935 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023935.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023935.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023935.step2.timeout-reversal.json`
  - **TC-023936** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback — TC-023936 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023936.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023936.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-023936.step2.void.json`
  - **TC-023937** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback — TC-023937 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023937.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023937.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023937.step2.timeout-reversal.json`
  - **TC-023938** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback — TC-023938 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023938.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023938.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-023938.step2.split-tender.json`
  - **TC-023939** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback — TC-023939 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023939.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023939.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023939.step2.timeout-reversal.json`
  - **TC-023940** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback — TC-023940 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023940.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023940.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023940.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023940.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023940.step4.timeout-reversal.json`
  - **TC-023941** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback — TC-023941 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023941.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023941.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023941.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023941.step3.totals.json`
  - **TC-023942** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback — TC-023942 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023942.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023942.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023942.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023942.step3.totals.json`
  - **TC-023943** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback — TC-023943 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023943.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023943.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023943.step2.totals.json`
  - **TC-023946** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback — TC-023946 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023946.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023947** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback — TC-023947 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023947.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023949** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback — TC-023949 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023949.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023820** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023820 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023820.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023821** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023821 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023821.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023823** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023823 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023823.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023824** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023824 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023824.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023825** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023825 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023825.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023827** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023827 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023827.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023828** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023828 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023828.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023832** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023832 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023832.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023833** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023833 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023833.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023834** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023834 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023834.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023835** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023835 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023835.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023836** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023836 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023836.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023837** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023837 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023837.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023838** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023838 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023838.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023838.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023838.step2.reversal.json`
  - **TC-023839** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023839 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023839.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023839.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023839.step2.timeout-reversal.json`
  - **TC-023840** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023840 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023840.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023840.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-023840.step2.void.json`
  - **TC-023841** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023841 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023841.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023841.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023841.step2.timeout-reversal.json`
  - **TC-023842** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023842 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023842.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023842.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-023842.step2.split-tender.json`
  - **TC-023843** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023843 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023843.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023843.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023843.step2.timeout-reversal.json`
  - **TC-023844** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023844 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023844.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023844.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023844.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023844.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023844.step4.timeout-reversal.json`
  - **TC-023845** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023845 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023845.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023845.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023845.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023845.step3.totals.json`
  - **TC-023846** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023846 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023846.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023846.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023846.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023846.step3.totals.json`
  - **TC-023847** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023847 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023847.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023847.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023847.step2.totals.json`
  - **TC-023851** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023851 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023851.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023853** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023853 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023853.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023854** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023854 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023854.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023855** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe — TC-023855 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023855.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023887** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-023887 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023887.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023888** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-023888 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023888.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023890** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-023890 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023890.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023891** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-023891 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023891.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023892** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-023892 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023892.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023894** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-023894 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023894.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023895** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-023895 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023895.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023899** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-023899 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023899.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023900** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-023900 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023900.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023901** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-023901 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023901.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023902** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-023902 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023902.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023903** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-023903 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023903.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023903.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023903.step2.reversal.json`
  - **TC-023904** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-023904 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023904.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023904.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023904.step2.timeout-reversal.json`
  - **TC-023905** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-023905 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023905.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023905.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-023905.step2.void.json`
  - **TC-023906** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-023906 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023906.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023906.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023906.step2.timeout-reversal.json`
  - **TC-023907** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-023907 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023907.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023907.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-023907.step2.split-tender.json`
  - **TC-023908** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-023908 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023908.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023908.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023908.step2.timeout-reversal.json`
  - **TC-023909** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-023909 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023909.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023909.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023909.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023909.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023909.step4.timeout-reversal.json`
  - **TC-023910** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-023910 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023910.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023910.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023910.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023910.step3.totals.json`
  - **TC-023911** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-023911 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023911.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023911.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-023911.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-023911.step3.totals.json`
  - **TC-023912** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-023912 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023912.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-023912.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023912.step2.totals.json`
  - **TC-023915** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-023915 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023915.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023916** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-023916 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023916.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-023918** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed — TC-023918 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023918.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024110** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-024110 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024110.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024111** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-024111 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024111.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024112** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-024112 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024112.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024112.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-024112.step2.void-return.json`
  - **TC-024113** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-024113 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024113.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024113.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-024113.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024113.step3.totals.json`
  - **TC-024114** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-024114 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024114.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024114.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024114.step2.totals.json`
  - **TC-024115** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe — TC-024115 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024115.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024128** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-024128 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024128.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024129** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-024129 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024129.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024130** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-024130 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024130.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024130.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-024130.step2.void-return.json`
  - **TC-024131** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-024131 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024131.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024131.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-024131.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024131.step3.totals.json`
  - **TC-024132** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-024132 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024132.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024132.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024132.step2.totals.json`
  - **TC-024133** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device — TC-024133 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024133.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACT** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024090** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contact Chip — TC-024090 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024090.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024091** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contact Chip — TC-024091 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024091.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024092** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contact Chip — TC-024092 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024092.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024092.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-024092.step2.void-return.json`
  - **TC-024093** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contact Chip — TC-024093 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024093.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024093.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-024093.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024093.step3.totals.json`
  - **TC-024094** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contact Chip — TC-024094 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024094.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024094.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024094.step2.totals.json`
  - **TC-024095** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contact Chip — TC-024095 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024095.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024157** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contact Chip — TC-024157 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024157.json` — 4 segments, 31 elements (12 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-024158** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contact Chip — TC-024158 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024158.json` — 4 segments, 32 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
  - **TC-024161** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contact Chip — TC-024161 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024161.json` — 4 segments, 33 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAA#` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024097** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contactless Chip — TC-024097 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024097.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024098** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contactless Chip — TC-024098 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024098.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024099** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contactless Chip — TC-024099 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024099.step1.return.json` — 4 segments, 66 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024099.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-024099.step2.void-return.json`
  - **TC-024100** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contactless Chip — TC-024100 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024100.step1.return.json` — 5 segments, 83 elements (32 provisional, 10 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024100.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-024100.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024100.step3.totals.json`
  - **TC-024101** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contactless Chip — TC-024101 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024101.step1.return.json` — 5 segments, 56 elements (23 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024101.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024101.step2.totals.json`
  - **TC-024102** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contactless Chip — TC-024102 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024102.json` — 4 segments, 39 elements (15 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_FALLBACK** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024122** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Chip Fallback — TC-024122 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024122.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024123** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Chip Fallback — TC-024123 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024123.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024124** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Chip Fallback — TC-024124 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024124.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024124.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-024124.step2.void-return.json`
  - **TC-024125** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Chip Fallback — TC-024125 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024125.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024125.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-024125.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024125.step3.totals.json`
  - **TC-024126** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Chip Fallback — TC-024126 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024126.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024126.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024126.step2.totals.json`
  - **TC-024127** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Chip Fallback — TC-024127 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024127.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MAGSTRIPE** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024104** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Magnetic Stripe — TC-024104 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024104.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024105** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Magnetic Stripe — TC-024105 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024105.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-024106** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Magnetic Stripe — TC-024106 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024106.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024106.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-024106.step2.void-return.json`
  - **TC-024107** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Magnetic Stripe — TC-024107 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024107.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024107.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-024107.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024107.step3.totals.json`
  - **TC-024108** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Magnetic Stripe — TC-024108 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024108.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024108.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024108.step2.totals.json`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MANUAL** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-024116** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Manual / Keyed — TC-024116 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024116.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024117** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Manual / Keyed — TC-024117 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024117.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7056` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-024118** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Manual / Keyed — TC-024118 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024118.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024118.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-024118.step2.void-return.json`
  - **TC-024119** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Manual / Keyed — TC-024119 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024119.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024119.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-024119.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-024119.step3.totals.json`
  - **TC-024120** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Manual / Keyed — TC-024120 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024120.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-024120.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-024120.step2.totals.json`
  - **TC-024121** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Manual / Keyed — TC-024121 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-024121.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7052` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-PROPRIETARY-COMDATA_CORPORATION-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Comdata Corporation Proprietary Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
