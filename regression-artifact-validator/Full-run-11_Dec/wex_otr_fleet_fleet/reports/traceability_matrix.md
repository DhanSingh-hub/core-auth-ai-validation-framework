# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-0348529f46` · Filter `full-atl105` · Selection `{"network": ["WEX_OTR_FLEET"], "platform": ["BUYPASS"], "program": ["FLEET"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T15:23:31.066197+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T15:23:32.440800+00:00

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
| Total scenarios / test cases | 88 / 190 |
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
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022947 |  | PASS | test_data/TD-TC-022947.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022948 |  | PASS | test_data/TD-TC-022948.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022949 |  | PASS | test_data/TD-TC-022949.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022950 |  | PASS | step 1: test_data/TD-TC-022950.step1.auth-only.json; step 2: test_data/TD-TC-022950.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022951 |  | PASS | step 1: test_data/TD-TC-022951.step1.auth-only.json; step 2: test_data/TD-TC-022951.step2.completion.json; step 3: test_data/TD-TC-022951.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022952 |  | PASS | step 1: test_data/TD-TC-022952.step1.auth-only.json; step 2: test_data/TD-TC-022952.step2.completion.json; step 3: test_data/TD-TC-022952.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022953 |  | PASS | step 1: test_data/TD-TC-022953.step1.auth-only.json; step 2: test_data/TD-TC-022953.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022954 |  | PASS | step 1: test_data/TD-TC-022954.step1.auth-only.json; step 2: test_data/TD-TC-022954.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022955 |  | PASS | step 1: test_data/TD-TC-022955.step1.auth-only.json; step 2: test_data/TD-TC-022955.step2.completion.json; step 3: test_data/TD-TC-022955.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022956 |  | PASS | step 1: test_data/TD-TC-022956.step1.auth-only.json; step 2: test_data/TD-TC-022956.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022957 |  | PASS | step 1: test_data/TD-TC-022957.step1.auth-only.json; step 2: test_data/TD-TC-022957.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022958 |  | PASS | test_data/TD-TC-022958.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-023009 |  | PASS | test_data/TD-TC-023009.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022972 |  | PASS | test_data/TD-TC-022972.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022973 |  | PASS | test_data/TD-TC-022973.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022974 |  | PASS | test_data/TD-TC-022974.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022975 |  | PASS | step 1: test_data/TD-TC-022975.step1.auth-only.json; step 2: test_data/TD-TC-022975.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022976 |  | PASS | step 1: test_data/TD-TC-022976.step1.auth-only.json; step 2: test_data/TD-TC-022976.step2.completion.json; step 3: test_data/TD-TC-022976.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022977 |  | PASS | step 1: test_data/TD-TC-022977.step1.auth-only.json; step 2: test_data/TD-TC-022977.step2.completion.json; step 3: test_data/TD-TC-022977.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022978 |  | PASS | step 1: test_data/TD-TC-022978.step1.auth-only.json; step 2: test_data/TD-TC-022978.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022979 |  | PASS | step 1: test_data/TD-TC-022979.step1.auth-only.json; step 2: test_data/TD-TC-022979.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022980 |  | PASS | step 1: test_data/TD-TC-022980.step1.auth-only.json; step 2: test_data/TD-TC-022980.step2.completion.json; step 3: test_data/TD-TC-022980.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022981 |  | PASS | step 1: test_data/TD-TC-022981.step1.auth-only.json; step 2: test_data/TD-TC-022981.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022982 |  | PASS | step 1: test_data/TD-TC-022982.step1.auth-only.json; step 2: test_data/TD-TC-022982.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-022983 |  | PASS | test_data/TD-TC-022983.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022934 |  | PASS | test_data/TD-TC-022934.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022935 |  | PASS | test_data/TD-TC-022935.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022936 |  | PASS | test_data/TD-TC-022936.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022937 |  | PASS | step 1: test_data/TD-TC-022937.step1.auth-only.json; step 2: test_data/TD-TC-022937.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022938 |  | PASS | step 1: test_data/TD-TC-022938.step1.auth-only.json; step 2: test_data/TD-TC-022938.step2.completion.json; step 3: test_data/TD-TC-022938.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022939 |  | PASS | step 1: test_data/TD-TC-022939.step1.auth-only.json; step 2: test_data/TD-TC-022939.step2.completion.json; step 3: test_data/TD-TC-022939.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022940 |  | PASS | step 1: test_data/TD-TC-022940.step1.auth-only.json; step 2: test_data/TD-TC-022940.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022941 |  | PASS | step 1: test_data/TD-TC-022941.step1.auth-only.json; step 2: test_data/TD-TC-022941.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022942 |  | PASS | step 1: test_data/TD-TC-022942.step1.auth-only.json; step 2: test_data/TD-TC-022942.step2.completion.json; step 3: test_data/TD-TC-022942.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022943 |  | PASS | step 1: test_data/TD-TC-022943.step1.auth-only.json; step 2: test_data/TD-TC-022943.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-022945 |  | PASS | step 1: test_data/TD-TC-022945.step1.auth-only.json; step 2: test_data/TD-TC-022945.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request | TC-023012 |  | PASS | test_data/TD-TC-023012.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-022959 |  | PASS | test_data/TD-TC-022959.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-022960 |  | PASS | test_data/TD-TC-022960.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-022961 |  | PASS | test_data/TD-TC-022961.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-022962 |  | PASS | step 1: test_data/TD-TC-022962.step1.auth-only.json; step 2: test_data/TD-TC-022962.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-022963 |  | PASS | step 1: test_data/TD-TC-022963.step1.auth-only.json; step 2: test_data/TD-TC-022963.step2.completion.json; step 3: test_data/TD-TC-022963.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-022964 |  | PASS | step 1: test_data/TD-TC-022964.step1.auth-only.json; step 2: test_data/TD-TC-022964.step2.completion.json; step 3: test_data/TD-TC-022964.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-022965 |  | PASS | step 1: test_data/TD-TC-022965.step1.auth-only.json; step 2: test_data/TD-TC-022965.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-022966 |  | PASS | step 1: test_data/TD-TC-022966.step1.auth-only.json; step 2: test_data/TD-TC-022966.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-022967 |  | PASS | step 1: test_data/TD-TC-022967.step1.auth-only.json; step 2: test_data/TD-TC-022967.step2.completion.json; step 3: test_data/TD-TC-022967.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-022968 |  | PASS | step 1: test_data/TD-TC-022968.step1.auth-only.json; step 2: test_data/TD-TC-022968.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-022970 |  | PASS | step 1: test_data/TD-TC-022970.step1.auth-only.json; step 2: test_data/TD-TC-022970.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MANUAL | business_scenario | request | TC-022971 |  | PASS | test_data/TD-TC-022971.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request | TC-023011 |  | PASS | test_data/TD-TC-023011.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022820 |  | PASS | test_data/TD-TC-022820.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022821 |  | PASS | test_data/TD-TC-022821.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022823 |  | PASS | test_data/TD-TC-022823.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022824 |  | PASS | test_data/TD-TC-022824.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022825 |  | PASS | test_data/TD-TC-022825.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022826 |  | PASS | test_data/TD-TC-022826.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022828 |  | PASS | test_data/TD-TC-022828.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022829 |  | PASS | test_data/TD-TC-022829.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022834 |  | PASS | test_data/TD-TC-022834.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022835 |  | PASS | test_data/TD-TC-022835.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022836 |  | PASS | test_data/TD-TC-022836.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022837 |  | PASS | test_data/TD-TC-022837.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022840 |  | PASS | step 1: test_data/TD-TC-022840.step1.purchase.json; step 2: test_data/TD-TC-022840.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022841 |  | PASS | step 1: test_data/TD-TC-022841.step1.purchase.json; step 2: test_data/TD-TC-022841.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022842 |  | PASS | step 1: test_data/TD-TC-022842.step1.purchase.json; step 2: test_data/TD-TC-022842.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022843 |  | PASS | step 1: test_data/TD-TC-022843.step1.purchase.json; step 2: test_data/TD-TC-022843.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022844 |  | PASS | step 1: test_data/TD-TC-022844.step1.purchase.json; step 2: test_data/TD-TC-022844.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022845 |  | PASS | step 1: test_data/TD-TC-022845.step1.purchase.json; step 2: test_data/TD-TC-022845.step2.timeout-reversal.json; step 3: test_data/TD-TC-022845.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022846 |  | PASS | step 1: test_data/TD-TC-022846.step1.purchase.json; step 2: test_data/TD-TC-022846.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022847 |  | PASS | step 1: test_data/TD-TC-022847.step1.purchase.json; step 2: test_data/TD-TC-022847.step2.timeout-reversal.json; step 3: test_data/TD-TC-022847.step3.timeout-reversal.json; step 4: test_data/TD-TC-022847.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022848 |  | PASS | step 1: test_data/TD-TC-022848.step1.purchase.json; step 2: test_data/TD-TC-022848.step2.reversal.json; step 3: test_data/TD-TC-022848.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022849 |  | PASS | step 1: test_data/TD-TC-022849.step1.purchase.json; step 2: test_data/TD-TC-022849.step2.timeout-reversal.json; step 3: test_data/TD-TC-022849.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022850 |  | PASS | step 1: test_data/TD-TC-022850.step1.purchase.json; step 2: test_data/TD-TC-022850.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022853 |  | PASS | test_data/TD-TC-022853.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022854 |  | PASS | test_data/TD-TC-022854.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022856 |  | PASS | test_data/TD-TC-022856.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022896 |  | PASS | test_data/TD-TC-022896.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022897 |  | PASS | test_data/TD-TC-022897.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022899 |  | PASS | test_data/TD-TC-022899.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022900 |  | PASS | test_data/TD-TC-022900.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022901 |  | PASS | test_data/TD-TC-022901.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022902 |  | PASS | test_data/TD-TC-022902.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022904 |  | PASS | test_data/TD-TC-022904.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022905 |  | PASS | test_data/TD-TC-022905.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022910 |  | PASS | test_data/TD-TC-022910.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022911 |  | PASS | test_data/TD-TC-022911.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022912 |  | PASS | test_data/TD-TC-022912.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022913 |  | PASS | test_data/TD-TC-022913.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022916 |  | PASS | test_data/TD-TC-022916.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022917 |  | PASS | step 1: test_data/TD-TC-022917.step1.purchase.json; step 2: test_data/TD-TC-022917.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022918 |  | PASS | step 1: test_data/TD-TC-022918.step1.purchase.json; step 2: test_data/TD-TC-022918.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022919 |  | PASS | step 1: test_data/TD-TC-022919.step1.purchase.json; step 2: test_data/TD-TC-022919.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022920 |  | PASS | step 1: test_data/TD-TC-022920.step1.purchase.json; step 2: test_data/TD-TC-022920.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022921 |  | PASS | step 1: test_data/TD-TC-022921.step1.purchase.json; step 2: test_data/TD-TC-022921.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022922 |  | PASS | step 1: test_data/TD-TC-022922.step1.purchase.json; step 2: test_data/TD-TC-022922.step2.timeout-reversal.json; step 3: test_data/TD-TC-022922.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022923 |  | PASS | step 1: test_data/TD-TC-022923.step1.purchase.json; step 2: test_data/TD-TC-022923.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022924 |  | PASS | step 1: test_data/TD-TC-022924.step1.purchase.json; step 2: test_data/TD-TC-022924.step2.timeout-reversal.json; step 3: test_data/TD-TC-022924.step3.timeout-reversal.json; step 4: test_data/TD-TC-022924.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022925 |  | PASS | step 1: test_data/TD-TC-022925.step1.purchase.json; step 2: test_data/TD-TC-022925.step2.reversal.json; step 3: test_data/TD-TC-022925.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022926 |  | PASS | step 1: test_data/TD-TC-022926.step1.purchase.json; step 2: test_data/TD-TC-022926.step2.timeout-reversal.json; step 3: test_data/TD-TC-022926.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022927 |  | PASS | step 1: test_data/TD-TC-022927.step1.purchase.json; step 2: test_data/TD-TC-022927.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022930 |  | PASS | test_data/TD-TC-022930.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022931 |  | PASS | test_data/TD-TC-022931.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-022933 |  | PASS | test_data/TD-TC-022933.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022774 |  | PASS | test_data/TD-TC-022774.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022775 |  | PASS | test_data/TD-TC-022775.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022777 |  | PASS | test_data/TD-TC-022777.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022778 |  | PASS | test_data/TD-TC-022778.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022779 |  | PASS | test_data/TD-TC-022779.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022780 |  | PASS | test_data/TD-TC-022780.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022782 |  | PASS | test_data/TD-TC-022782.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022783 |  | PASS | test_data/TD-TC-022783.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022789 |  | PASS | test_data/TD-TC-022789.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022790 |  | PASS | test_data/TD-TC-022790.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022791 |  | PASS | test_data/TD-TC-022791.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022792 |  | PASS | test_data/TD-TC-022792.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022793 |  | PASS | test_data/TD-TC-022793.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022796 |  | PASS | test_data/TD-TC-022796.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022797 |  | PASS | test_data/TD-TC-022797.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022798 |  | PASS | step 1: test_data/TD-TC-022798.step1.purchase.json; step 2: test_data/TD-TC-022798.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022799 |  | PASS | step 1: test_data/TD-TC-022799.step1.purchase.json; step 2: test_data/TD-TC-022799.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022800 |  | PASS | step 1: test_data/TD-TC-022800.step1.purchase.json; step 2: test_data/TD-TC-022800.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022801 |  | PASS | step 1: test_data/TD-TC-022801.step1.purchase.json; step 2: test_data/TD-TC-022801.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022802 |  | PASS | step 1: test_data/TD-TC-022802.step1.purchase.json; step 2: test_data/TD-TC-022802.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022803 |  | PASS | step 1: test_data/TD-TC-022803.step1.purchase.json; step 2: test_data/TD-TC-022803.step2.timeout-reversal.json; step 3: test_data/TD-TC-022803.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022804 |  | PASS | step 1: test_data/TD-TC-022804.step1.purchase.json; step 2: test_data/TD-TC-022804.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022805 |  | PASS | step 1: test_data/TD-TC-022805.step1.purchase.json; step 2: test_data/TD-TC-022805.step2.timeout-reversal.json; step 3: test_data/TD-TC-022805.step3.timeout-reversal.json; step 4: test_data/TD-TC-022805.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022806 |  | PASS | step 1: test_data/TD-TC-022806.step1.purchase.json; step 2: test_data/TD-TC-022806.step2.reversal.json; step 3: test_data/TD-TC-022806.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022807 |  | PASS | step 1: test_data/TD-TC-022807.step1.purchase.json; step 2: test_data/TD-TC-022807.step2.timeout-reversal.json; step 3: test_data/TD-TC-022807.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022808 |  | PASS | step 1: test_data/TD-TC-022808.step1.purchase.json; step 2: test_data/TD-TC-022808.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022812 |  | PASS | test_data/TD-TC-022812.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022814 |  | PASS | test_data/TD-TC-022814.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022815 |  | PASS | test_data/TD-TC-022815.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022816 |  | PASS | test_data/TD-TC-022816.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022817 |  | PASS | test_data/TD-TC-022817.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022818 |  | PASS | test_data/TD-TC-022818.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE | business_scenario | request | TC-022819 |  | PASS | test_data/TD-TC-022819.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022857 |  | PASS | test_data/TD-TC-022857.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022858 |  | PASS | test_data/TD-TC-022858.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022860 |  | PASS | test_data/TD-TC-022860.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022861 |  | PASS | test_data/TD-TC-022861.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022862 |  | PASS | test_data/TD-TC-022862.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022863 |  | PASS | test_data/TD-TC-022863.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022865 |  | PASS | test_data/TD-TC-022865.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022866 |  | PASS | test_data/TD-TC-022866.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022872 |  | PASS | test_data/TD-TC-022872.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022873 |  | PASS | test_data/TD-TC-022873.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022874 |  | PASS | test_data/TD-TC-022874.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022875 |  | PASS | test_data/TD-TC-022875.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022878 |  | PASS | test_data/TD-TC-022878.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022879 |  | PASS | step 1: test_data/TD-TC-022879.step1.purchase.json; step 2: test_data/TD-TC-022879.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022880 |  | PASS | step 1: test_data/TD-TC-022880.step1.purchase.json; step 2: test_data/TD-TC-022880.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022881 |  | PASS | step 1: test_data/TD-TC-022881.step1.purchase.json; step 2: test_data/TD-TC-022881.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022882 |  | PASS | step 1: test_data/TD-TC-022882.step1.purchase.json; step 2: test_data/TD-TC-022882.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022883 |  | PASS | step 1: test_data/TD-TC-022883.step1.purchase.json; step 2: test_data/TD-TC-022883.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022884 |  | PASS | step 1: test_data/TD-TC-022884.step1.purchase.json; step 2: test_data/TD-TC-022884.step2.timeout-reversal.json; step 3: test_data/TD-TC-022884.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022885 |  | PASS | step 1: test_data/TD-TC-022885.step1.purchase.json; step 2: test_data/TD-TC-022885.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022886 |  | PASS | step 1: test_data/TD-TC-022886.step1.purchase.json; step 2: test_data/TD-TC-022886.step2.timeout-reversal.json; step 3: test_data/TD-TC-022886.step3.timeout-reversal.json; step 4: test_data/TD-TC-022886.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022887 |  | PASS | step 1: test_data/TD-TC-022887.step1.purchase.json; step 2: test_data/TD-TC-022887.step2.reversal.json; step 3: test_data/TD-TC-022887.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022888 |  | PASS | step 1: test_data/TD-TC-022888.step1.purchase.json; step 2: test_data/TD-TC-022888.step2.timeout-reversal.json; step 3: test_data/TD-TC-022888.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022889 |  | PASS | step 1: test_data/TD-TC-022889.step1.purchase.json; step 2: test_data/TD-TC-022889.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022892 |  | PASS | test_data/TD-TC-022892.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022893 |  | PASS | test_data/TD-TC-022893.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL | business_scenario | request | TC-022895 |  | PASS | test_data/TD-TC-022895.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022991 |  | PASS | test_data/TD-TC-022991.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022992 |  | PASS | test_data/TD-TC-022992.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022993 |  | PASS | step 1: test_data/TD-TC-022993.step1.return.json; step 2: test_data/TD-TC-022993.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022994 |  | PASS | step 1: test_data/TD-TC-022994.step1.return.json; step 2: test_data/TD-TC-022994.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022995 |  | PASS | step 1: test_data/TD-TC-022995.step1.return.json; step 2: test_data/TD-TC-022995.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-022996 |  | PASS | test_data/TD-TC-022996.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-023003 |  | PASS | test_data/TD-TC-023003.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-023004 |  | PASS | test_data/TD-TC-023004.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-023005 |  | PASS | step 1: test_data/TD-TC-023005.step1.return.json; step 2: test_data/TD-TC-023005.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-023006 |  | PASS | step 1: test_data/TD-TC-023006.step1.return.json; step 2: test_data/TD-TC-023006.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-023007 |  | PASS | step 1: test_data/TD-TC-023007.step1.return.json; step 2: test_data/TD-TC-023007.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-023008 |  | PASS | test_data/TD-TC-023008.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request | TC-023013 |  | PASS | test_data/TD-TC-023013.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MAGSTRIPE | business_scenario | request | TC-022984 |  | PASS | test_data/TD-TC-022984.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MAGSTRIPE | business_scenario | request | TC-022985 |  | PASS | test_data/TD-TC-022985.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MAGSTRIPE | business_scenario | request | TC-022986 |  | PASS | step 1: test_data/TD-TC-022986.step1.return.json; step 2: test_data/TD-TC-022986.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MAGSTRIPE | business_scenario | request | TC-022987 |  | PASS | step 1: test_data/TD-TC-022987.step1.return.json; step 2: test_data/TD-TC-022987.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MAGSTRIPE | business_scenario | request | TC-022988 |  | PASS | step 1: test_data/TD-TC-022988.step1.return.json; step 2: test_data/TD-TC-022988.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MAGSTRIPE | business_scenario | request | TC-022990 |  | PASS | step 1: test_data/TD-TC-022990.step1.return.json; step 2: test_data/TD-TC-022990.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MAGSTRIPE | business_scenario | request | TC-023010 |  | PASS | test_data/TD-TC-023010.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MAGSTRIPE | business_scenario | request | TC-023014 |  | PASS | test_data/TD-TC-023014.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MANUAL | business_scenario | request | TC-022997 |  | PASS | test_data/TD-TC-022997.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MANUAL | business_scenario | request | TC-022998 |  | PASS | test_data/TD-TC-022998.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MANUAL | business_scenario | request | TC-022999 |  | PASS | step 1: test_data/TD-TC-022999.step1.return.json; step 2: test_data/TD-TC-022999.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MANUAL | business_scenario | request | TC-023000 |  | PASS | step 1: test_data/TD-TC-023000.step1.return.json; step 2: test_data/TD-TC-023000.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MANUAL | business_scenario | request | TC-023001 |  | PASS | step 1: test_data/TD-TC-023001.step1.return.json; step 2: test_data/TD-TC-023001.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MANUAL | business_scenario | request | TC-023002 |  | PASS | test_data/TD-TC-023002.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-796590A0 | BUYPASS ATL105 WEX OTR Fleet Fleet | TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-796590A0 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 WEX OTR Fleet Fleet
Segment `UNMAPPED` · Source page 513 · Derivation `business_requirement`

- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022947** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-022947 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022947.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022948** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-022948 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022948.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022949** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-022949 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022949.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022950** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-022950 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022950.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022950.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022950.step2.completion.json`
  - **TC-022951** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-022951 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022951.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022951.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022951.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-022951.step3.reversal.json`
  - **TC-022952** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-022952 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022952.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022952.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022952.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022952.step3.timeout-reversal.json`
  - **TC-022953** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-022953 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022953.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022953.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022953.step2.completion.json`
  - **TC-022954** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-022954 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022954.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022954.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022954.step2.completion.json`
  - **TC-022955** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-022955 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022955.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022955.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022955.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022955.step3.totals.json`
  - **TC-022956** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-022956 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022956.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022956.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022956.step2.totals.json`
  - **TC-022957** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-022957 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022957.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022957.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022957.step2.completion.json`
  - **TC-022958** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-022958 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022958.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023009** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe — TC-023009 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023009.json` — 5 segments, 42 elements (20 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022972** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-022972 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022972.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022973** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-022973 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022973.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022974** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-022974 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022974.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022975** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-022975 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022975.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022975.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022975.step2.completion.json`
  - **TC-022976** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-022976 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022976.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022976.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022976.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-022976.step3.reversal.json`
  - **TC-022977** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-022977 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022977.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022977.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022977.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022977.step3.timeout-reversal.json`
  - **TC-022978** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-022978 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022978.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022978.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022978.step2.completion.json`
  - **TC-022979** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-022979 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022979.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022979.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022979.step2.completion.json`
  - **TC-022980** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-022980 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022980.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022980.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022980.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022980.step3.totals.json`
  - **TC-022981** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-022981 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022981.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022981.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022981.step2.totals.json`
  - **TC-022982** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-022982 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022982.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022982.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022982.step2.completion.json`
  - **TC-022983** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device — TC-022983 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022983.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022934** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe — TC-022934 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022934.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022935** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe — TC-022935 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022935.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022936** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe — TC-022936 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022936.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022937** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe — TC-022937 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022937.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022937.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022937.step2.completion.json`
  - **TC-022938** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe — TC-022938 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022938.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022938.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022938.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-022938.step3.reversal.json`
  - **TC-022939** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe — TC-022939 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022939.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022939.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022939.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022939.step3.timeout-reversal.json`
  - **TC-022940** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe — TC-022940 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022940.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022940.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022940.step2.completion.json`
  - **TC-022941** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe — TC-022941 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022941.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022941.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022941.step2.completion.json`
  - **TC-022942** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe — TC-022942 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022942.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022942.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022942.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022942.step3.totals.json`
  - **TC-022943** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe — TC-022943 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022943.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022943.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022943.step2.totals.json`
  - **TC-022945** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe — TC-022945 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022945.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022945.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022945.step2.completion.json`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023012** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe — TC-023012 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023012.json` — 5 segments, 42 elements (19 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MANUAL** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022959** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed — TC-022959 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022959.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022960** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed — TC-022960 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022960.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3083` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022961** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed — TC-022961 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022961.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022962** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed — TC-022962 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022962.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022962.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022962.step2.completion.json`
  - **TC-022963** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed — TC-022963 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022963.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022963.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022963.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-022963.step3.reversal.json`
  - **TC-022964** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed — TC-022964 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022964.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022964.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022964.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022964.step3.timeout-reversal.json`
  - **TC-022965** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed — TC-022965 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022965.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022965.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022965.step2.completion.json`
  - **TC-022966** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed — TC-022966 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022966.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022966.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022966.step2.completion.json`
  - **TC-022967** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed — TC-022967 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022967.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022967.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022967.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022967.step3.totals.json`
  - **TC-022968** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed — TC-022968 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022968.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022968.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022968.step2.totals.json`
  - **TC-022970** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed — TC-022970 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022970.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-022970.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-022970.step2.completion.json`
  - **TC-022971** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed — TC-022971 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022971.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023011** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed — TC-023011 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023011.json` — 5 segments, 42 elements (20 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 081` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_OTR_FLEET-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022820** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022820 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022820.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022821** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022821 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022821.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022823** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022823 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022823.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022824** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022824 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022824.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022825** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022825 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022825.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022826** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022826 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022826.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022828** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022828 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022828.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022829** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022829 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022829.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022834** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022834 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022834.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022835** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022835 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022835.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022836** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022836 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022836.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022837** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022837 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022837.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022840** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022840 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022840.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022840.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022840.step2.reversal.json`
  - **TC-022841** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022841 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022841.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022841.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022841.step2.timeout-reversal.json`
  - **TC-022842** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022842 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022842.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022842.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-022842.step2.void.json`
  - **TC-022843** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022843 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022843.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022843.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022843.step2.timeout-reversal.json`
  - **TC-022844** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022844 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022844.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022844.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-022844.step2.split-tender.json`
  - **TC-022845** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022845 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022845.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022845.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022845.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-022845.step3.purchase.json`
  - **TC-022846** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022846 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022846.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022846.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022846.step2.timeout-reversal.json`
  - **TC-022847** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022847 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022847.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022847.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022847.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022847.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022847.step4.timeout-reversal.json`
  - **TC-022848** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022848 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022848.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022848.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022848.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022848.step3.totals.json`
  - **TC-022849** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022849 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022849.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022849.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022849.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022849.step3.totals.json`
  - **TC-022850** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022850 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022850.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022850.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022850.step2.totals.json`
  - **TC-022853** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022853 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022853.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022854** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022854 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022854.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022856** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-022856 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022856.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022896** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022896 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022896.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022897** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022897 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022897.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022899** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022899 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022899.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022900** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022900 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022900.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022901** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022901 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022901.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022902** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022902 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022902.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022904** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022904 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022904.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022905** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022905 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022905.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022910** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022910 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022910.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022911** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022911 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022911.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022912** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022912 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022912.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022913** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022913 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022913.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022916** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022916 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022916.json` — 6 segments, 51 elements (24 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022917** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022917 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022917.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022917.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022917.step2.reversal.json`
  - **TC-022918** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022918 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022918.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022918.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022918.step2.timeout-reversal.json`
  - **TC-022919** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022919 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022919.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022919.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-022919.step2.void.json`
  - **TC-022920** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022920 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022920.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022920.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022920.step2.timeout-reversal.json`
  - **TC-022921** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022921 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022921.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022921.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-022921.step2.split-tender.json`
  - **TC-022922** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022922 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022922.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022922.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022922.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-022922.step3.purchase.json`
  - **TC-022923** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022923 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022923.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022923.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022923.step2.timeout-reversal.json`
  - **TC-022924** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022924 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022924.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022924.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022924.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022924.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022924.step4.timeout-reversal.json`
  - **TC-022925** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022925 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022925.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022925.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022925.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022925.step3.totals.json`
  - **TC-022926** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022926 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022926.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022926.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022926.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022926.step3.totals.json`
  - **TC-022927** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022927 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022927.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022927.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022927.step2.totals.json`
  - **TC-022930** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022930 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022930.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022931** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022931 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022931.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022933** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-022933 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022933.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022774** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022774 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022774.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022775** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022775 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022775.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022777** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022777 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022777.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022778** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022778 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022778.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022779** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022779 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022779.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022780** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022780 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022780.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022782** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022782 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022782.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022783** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022783 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022783.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022789** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022789 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022789.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022790** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022790 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022790.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022791** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022791 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022791.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022792** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022792 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022792.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022793** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022793 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022793.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022796** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022796 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022796.json` — 5 segments, 52 elements (24 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022797** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022797 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022797.json` — 5 segments, 49 elements (21 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022798** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022798 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022798.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022798.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022798.step2.reversal.json`
  - **TC-022799** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022799 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022799.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022799.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022799.step2.timeout-reversal.json`
  - **TC-022800** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022800 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022800.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022800.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-022800.step2.void.json`
  - **TC-022801** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022801 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022801.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022801.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022801.step2.timeout-reversal.json`
  - **TC-022802** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022802 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022802.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022802.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-022802.step2.split-tender.json`
  - **TC-022803** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022803 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022803.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022803.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022803.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-022803.step3.purchase.json`
  - **TC-022804** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022804 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022804.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022804.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022804.step2.timeout-reversal.json`
  - **TC-022805** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022805 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022805.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022805.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022805.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022805.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022805.step4.timeout-reversal.json`
  - **TC-022806** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022806 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022806.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022806.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022806.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022806.step3.totals.json`
  - **TC-022807** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022807 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022807.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022807.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022807.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022807.step3.totals.json`
  - **TC-022808** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022808 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022808.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022808.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022808.step2.totals.json`
  - **TC-022812** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022812 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022812.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022814** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022814 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022814.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022815** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022815 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022815.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022816** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022816 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022816.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022817** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022817 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022817.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022818** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022818 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022818.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022819** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe — TC-022819 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022819.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022857** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022857 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022857.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022858** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022858 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022858.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0083` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022860** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022860 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022860.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022861** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022861 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022861.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022862** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022862 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022862.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022863** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022863 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022863.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022865** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022865 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022865.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022866** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022866 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022866.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022872** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022872 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022872.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022873** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022873 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022873.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022874** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022874 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022874.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022875** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022875 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022875.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022878** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022878 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022878.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022879** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022879 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022879.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022879.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022879.step2.reversal.json`
  - **TC-022880** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022880 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022880.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022880.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022880.step2.timeout-reversal.json`
  - **TC-022881** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022881 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022881.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022881.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-022881.step2.void.json`
  - **TC-022882** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022882 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022882.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022882.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022882.step2.timeout-reversal.json`
  - **TC-022883** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022883 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022883.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022883.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-022883.step2.split-tender.json`
  - **TC-022884** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022884 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022884.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022884.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022884.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-022884.step3.purchase.json`
  - **TC-022885** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022885 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022885.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022885.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022885.step2.timeout-reversal.json`
  - **TC-022886** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022886 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022886.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022886.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022886.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022886.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022886.step4.timeout-reversal.json`
  - **TC-022887** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022887 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022887.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022887.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022887.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022887.step3.totals.json`
  - **TC-022888** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022888 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022888.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022888.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-022888.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-022888.step3.totals.json`
  - **TC-022889** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022889 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022889.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-022889.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022889.step2.totals.json`
  - **TC-022892** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022892 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022892.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022893** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022893 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022893.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022895** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed — TC-022895 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022895.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022991** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe — TC-022991 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022991.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022992** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe — TC-022992 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022992.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022993** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe — TC-022993 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022993.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022993.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022993.step2.reversal.json`
  - **TC-022994** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe — TC-022994 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022994.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022994.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022994.step2.reversal.json`
  - **TC-022995** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe — TC-022995 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022995.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022995.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022995.step2.totals.json`
  - **TC-022996** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe — TC-022996 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022996.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023003** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-023003 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023003.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023004** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-023004 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023004.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-023005** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-023005 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023005.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023005.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023005.step2.reversal.json`
  - **TC-023006** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-023006 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023006.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023006.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023006.step2.reversal.json`
  - **TC-023007** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-023007 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023007.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023007.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023007.step2.totals.json`
  - **TC-023008** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-023008 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023008.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-023013** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-023013 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023013.json` — 5 segments, 42 elements (20 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MAGSTRIPE** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022984** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe — TC-022984 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022984.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022985** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe — TC-022985 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022985.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-022986** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe — TC-022986 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022986.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022986.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022986.step2.reversal.json`
  - **TC-022987** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe — TC-022987 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022987.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022987.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022987.step2.reversal.json`
  - **TC-022988** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe — TC-022988 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022988.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022988.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-022988.step2.totals.json`
  - **TC-022990** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe — TC-022990 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022990.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022990.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-022990.step2.void-return.json`
  - **TC-023010** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe — TC-023010 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023010.json` — 5 segments, 41 elements (19 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-023014** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe — TC-023014 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023014.json` — 5 segments, 41 elements (19 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 114` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MANUAL** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-022997** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed — TC-022997 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022997.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022998** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed — TC-022998 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022998.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7083` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-022999** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed — TC-022999 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-022999.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-022999.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-022999.step2.reversal.json`
  - **TC-023000** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed — TC-023000 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023000.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023000.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-023000.step2.reversal.json`
  - **TC-023001** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed — TC-023001 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023001.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-023001.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-023001.step2.totals.json`
  - **TC-023002** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed — TC-023002 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-023002.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_OTR_FLEET-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
