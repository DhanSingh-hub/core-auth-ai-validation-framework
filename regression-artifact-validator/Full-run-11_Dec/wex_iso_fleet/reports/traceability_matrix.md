# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-edaee56394` · Filter `full-atl105` · Selection `{"network": ["WEX_ISO"], "platform": ["BUYPASS"], "program": ["FLEET"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T14:46:23.416065+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T14:46:25.095486+00:00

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
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018243 |  | PASS | test_data/TD-TC-018243.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018244 |  | PASS | test_data/TD-TC-018244.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018245 |  | PASS | test_data/TD-TC-018245.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018246 |  | PASS | step 1: test_data/TD-TC-018246.step1.auth-only.json; step 2: test_data/TD-TC-018246.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018247 |  | PASS | step 1: test_data/TD-TC-018247.step1.auth-only.json; step 2: test_data/TD-TC-018247.step2.completion.json; step 3: test_data/TD-TC-018247.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018248 |  | PASS | step 1: test_data/TD-TC-018248.step1.auth-only.json; step 2: test_data/TD-TC-018248.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018249 |  | PASS | step 1: test_data/TD-TC-018249.step1.auth-only.json; step 2: test_data/TD-TC-018249.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018250 |  | PASS | step 1: test_data/TD-TC-018250.step1.auth-only.json; step 2: test_data/TD-TC-018250.step2.completion.json; step 3: test_data/TD-TC-018250.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018251 |  | PASS | step 1: test_data/TD-TC-018251.step1.auth-only.json; step 2: test_data/TD-TC-018251.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018252 |  | PASS | step 1: test_data/TD-TC-018252.step1.auth-only.json; step 2: test_data/TD-TC-018252.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018253 |  | PASS | test_data/TD-TC-018253.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018302 |  | PASS | test_data/TD-TC-018302.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018266 |  | PASS | test_data/TD-TC-018266.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018267 |  | PASS | test_data/TD-TC-018267.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018268 |  | PASS | test_data/TD-TC-018268.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018269 |  | PASS | step 1: test_data/TD-TC-018269.step1.auth-only.json; step 2: test_data/TD-TC-018269.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018270 |  | PASS | step 1: test_data/TD-TC-018270.step1.auth-only.json; step 2: test_data/TD-TC-018270.step2.completion.json; step 3: test_data/TD-TC-018270.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018271 |  | PASS | step 1: test_data/TD-TC-018271.step1.auth-only.json; step 2: test_data/TD-TC-018271.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018272 |  | PASS | step 1: test_data/TD-TC-018272.step1.auth-only.json; step 2: test_data/TD-TC-018272.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018273 |  | PASS | step 1: test_data/TD-TC-018273.step1.auth-only.json; step 2: test_data/TD-TC-018273.step2.completion.json; step 3: test_data/TD-TC-018273.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018274 |  | PASS | step 1: test_data/TD-TC-018274.step1.auth-only.json; step 2: test_data/TD-TC-018274.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018275 |  | PASS | step 1: test_data/TD-TC-018275.step1.auth-only.json; step 2: test_data/TD-TC-018275.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-018276 |  | PASS | test_data/TD-TC-018276.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018231 |  | PASS | test_data/TD-TC-018231.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018232 |  | PASS | test_data/TD-TC-018232.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018233 |  | PASS | test_data/TD-TC-018233.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018234 |  | PASS | step 1: test_data/TD-TC-018234.step1.auth-only.json; step 2: test_data/TD-TC-018234.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018235 |  | PASS | step 1: test_data/TD-TC-018235.step1.auth-only.json; step 2: test_data/TD-TC-018235.step2.completion.json; step 3: test_data/TD-TC-018235.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018236 |  | PASS | step 1: test_data/TD-TC-018236.step1.auth-only.json; step 2: test_data/TD-TC-018236.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018237 |  | PASS | step 1: test_data/TD-TC-018237.step1.auth-only.json; step 2: test_data/TD-TC-018237.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018238 |  | PASS | step 1: test_data/TD-TC-018238.step1.auth-only.json; step 2: test_data/TD-TC-018238.step2.completion.json; step 3: test_data/TD-TC-018238.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018239 |  | PASS | step 1: test_data/TD-TC-018239.step1.auth-only.json; step 2: test_data/TD-TC-018239.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-018241 |  | PASS | step 1: test_data/TD-TC-018241.step1.auth-only.json; step 2: test_data/TD-TC-018241.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request | TC-018305 |  | PASS | test_data/TD-TC-018305.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MANUAL | business_scenario | request | TC-018254 |  | PASS | test_data/TD-TC-018254.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MANUAL | business_scenario | request | TC-018255 |  | PASS | test_data/TD-TC-018255.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MANUAL | business_scenario | request | TC-018256 |  | PASS | test_data/TD-TC-018256.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MANUAL | business_scenario | request | TC-018257 |  | PASS | step 1: test_data/TD-TC-018257.step1.auth-only.json; step 2: test_data/TD-TC-018257.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MANUAL | business_scenario | request | TC-018258 |  | PASS | step 1: test_data/TD-TC-018258.step1.auth-only.json; step 2: test_data/TD-TC-018258.step2.completion.json; step 3: test_data/TD-TC-018258.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MANUAL | business_scenario | request | TC-018259 |  | PASS | step 1: test_data/TD-TC-018259.step1.auth-only.json; step 2: test_data/TD-TC-018259.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MANUAL | business_scenario | request | TC-018260 |  | PASS | step 1: test_data/TD-TC-018260.step1.auth-only.json; step 2: test_data/TD-TC-018260.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MANUAL | business_scenario | request | TC-018261 |  | PASS | step 1: test_data/TD-TC-018261.step1.auth-only.json; step 2: test_data/TD-TC-018261.step2.completion.json; step 3: test_data/TD-TC-018261.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MANUAL | business_scenario | request | TC-018262 |  | PASS | step 1: test_data/TD-TC-018262.step1.auth-only.json; step 2: test_data/TD-TC-018262.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MANUAL | business_scenario | request | TC-018264 |  | PASS | step 1: test_data/TD-TC-018264.step1.auth-only.json; step 2: test_data/TD-TC-018264.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MANUAL | business_scenario | request | TC-018265 |  | PASS | test_data/TD-TC-018265.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request | TC-018304 |  | PASS | test_data/TD-TC-018304.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018135 |  | PASS | test_data/TD-TC-018135.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018136 |  | PASS | test_data/TD-TC-018136.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018138 |  | PASS | test_data/TD-TC-018138.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018139 |  | PASS | test_data/TD-TC-018139.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018140 |  | PASS | test_data/TD-TC-018140.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018141 |  | PASS | test_data/TD-TC-018141.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018143 |  | PASS | test_data/TD-TC-018143.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018144 |  | PASS | test_data/TD-TC-018144.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018149 |  | PASS | test_data/TD-TC-018149.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018150 |  | PASS | test_data/TD-TC-018150.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018151 |  | PASS | test_data/TD-TC-018151.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018152 |  | PASS | test_data/TD-TC-018152.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018155 |  | PASS | step 1: test_data/TD-TC-018155.step1.purchase.json; step 2: test_data/TD-TC-018155.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018156 |  | PASS | step 1: test_data/TD-TC-018156.step1.purchase.json; step 2: test_data/TD-TC-018156.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018157 |  | PASS | step 1: test_data/TD-TC-018157.step1.purchase.json; step 2: test_data/TD-TC-018157.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018158 |  | PASS | step 1: test_data/TD-TC-018158.step1.purchase.json; step 2: test_data/TD-TC-018158.step2.reversal.json; step 3: test_data/TD-TC-018158.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018159 |  | PASS | step 1: test_data/TD-TC-018159.step1.purchase.json; step 2: test_data/TD-TC-018159.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018162 |  | PASS | test_data/TD-TC-018162.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018163 |  | PASS | test_data/TD-TC-018163.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018165 |  | PASS | test_data/TD-TC-018165.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018199 |  | PASS | test_data/TD-TC-018199.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018200 |  | PASS | test_data/TD-TC-018200.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018202 |  | PASS | test_data/TD-TC-018202.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018203 |  | PASS | test_data/TD-TC-018203.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018204 |  | PASS | test_data/TD-TC-018204.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018205 |  | PASS | test_data/TD-TC-018205.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018207 |  | PASS | test_data/TD-TC-018207.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018208 |  | PASS | test_data/TD-TC-018208.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018213 |  | PASS | test_data/TD-TC-018213.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018214 |  | PASS | test_data/TD-TC-018214.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018215 |  | PASS | test_data/TD-TC-018215.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018216 |  | PASS | test_data/TD-TC-018216.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018219 |  | PASS | test_data/TD-TC-018219.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018220 |  | PASS | step 1: test_data/TD-TC-018220.step1.purchase.json; step 2: test_data/TD-TC-018220.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018221 |  | PASS | step 1: test_data/TD-TC-018221.step1.purchase.json; step 2: test_data/TD-TC-018221.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018222 |  | PASS | step 1: test_data/TD-TC-018222.step1.purchase.json; step 2: test_data/TD-TC-018222.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018223 |  | PASS | step 1: test_data/TD-TC-018223.step1.purchase.json; step 2: test_data/TD-TC-018223.step2.reversal.json; step 3: test_data/TD-TC-018223.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018224 |  | PASS | step 1: test_data/TD-TC-018224.step1.purchase.json; step 2: test_data/TD-TC-018224.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018227 |  | PASS | test_data/TD-TC-018227.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018228 |  | PASS | test_data/TD-TC-018228.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-018230 |  | PASS | test_data/TD-TC-018230.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018094 |  | PASS | test_data/TD-TC-018094.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018095 |  | PASS | test_data/TD-TC-018095.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018097 |  | PASS | test_data/TD-TC-018097.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018098 |  | PASS | test_data/TD-TC-018098.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018099 |  | PASS | test_data/TD-TC-018099.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018100 |  | PASS | test_data/TD-TC-018100.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018102 |  | PASS | test_data/TD-TC-018102.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018103 |  | PASS | test_data/TD-TC-018103.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018109 |  | PASS | test_data/TD-TC-018109.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018110 |  | PASS | test_data/TD-TC-018110.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018111 |  | PASS | test_data/TD-TC-018111.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018112 |  | PASS | test_data/TD-TC-018112.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018113 |  | PASS | test_data/TD-TC-018113.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018116 |  | PASS | test_data/TD-TC-018116.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018117 |  | PASS | test_data/TD-TC-018117.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018118 |  | PASS | step 1: test_data/TD-TC-018118.step1.purchase.json; step 2: test_data/TD-TC-018118.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018119 |  | PASS | step 1: test_data/TD-TC-018119.step1.purchase.json; step 2: test_data/TD-TC-018119.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018120 |  | PASS | step 1: test_data/TD-TC-018120.step1.purchase.json; step 2: test_data/TD-TC-018120.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018121 |  | PASS | step 1: test_data/TD-TC-018121.step1.purchase.json; step 2: test_data/TD-TC-018121.step2.reversal.json; step 3: test_data/TD-TC-018121.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018122 |  | PASS | step 1: test_data/TD-TC-018122.step1.purchase.json; step 2: test_data/TD-TC-018122.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018126 |  | PASS | test_data/TD-TC-018126.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018128 |  | PASS | test_data/TD-TC-018128.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018129 |  | PASS | test_data/TD-TC-018129.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018130 |  | PASS | test_data/TD-TC-018130.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018131 |  | PASS | test_data/TD-TC-018131.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018132 |  | PASS | test_data/TD-TC-018132.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018133 |  | PASS | test_data/TD-TC-018133.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE | business_scenario | request | TC-018134 |  | PASS | test_data/TD-TC-018134.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL | business_scenario | request | TC-018166 |  | PASS | test_data/TD-TC-018166.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL | business_scenario | request | TC-018167 |  | PASS | test_data/TD-TC-018167.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL | business_scenario | request | TC-018169 |  | PASS | test_data/TD-TC-018169.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL | business_scenario | request | TC-018170 |  | PASS | test_data/TD-TC-018170.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL | business_scenario | request | TC-018171 |  | PASS | test_data/TD-TC-018171.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL | business_scenario | request | TC-018172 |  | PASS | test_data/TD-TC-018172.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL | business_scenario | request | TC-018174 |  | PASS | test_data/TD-TC-018174.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL | business_scenario | request | TC-018175 |  | PASS | test_data/TD-TC-018175.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL | business_scenario | request | TC-018181 |  | PASS | test_data/TD-TC-018181.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL | business_scenario | request | TC-018182 |  | PASS | test_data/TD-TC-018182.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL | business_scenario | request | TC-018183 |  | PASS | test_data/TD-TC-018183.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL | business_scenario | request | TC-018184 |  | PASS | test_data/TD-TC-018184.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL | business_scenario | request | TC-018187 |  | PASS | test_data/TD-TC-018187.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL | business_scenario | request | TC-018188 |  | PASS | step 1: test_data/TD-TC-018188.step1.purchase.json; step 2: test_data/TD-TC-018188.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL | business_scenario | request | TC-018189 |  | PASS | step 1: test_data/TD-TC-018189.step1.purchase.json; step 2: test_data/TD-TC-018189.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL | business_scenario | request | TC-018190 |  | PASS | step 1: test_data/TD-TC-018190.step1.purchase.json; step 2: test_data/TD-TC-018190.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL | business_scenario | request | TC-018191 |  | PASS | step 1: test_data/TD-TC-018191.step1.purchase.json; step 2: test_data/TD-TC-018191.step2.reversal.json; step 3: test_data/TD-TC-018191.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL | business_scenario | request | TC-018192 |  | PASS | step 1: test_data/TD-TC-018192.step1.purchase.json; step 2: test_data/TD-TC-018192.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL | business_scenario | request | TC-018195 |  | PASS | test_data/TD-TC-018195.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL | business_scenario | request | TC-018196 |  | PASS | test_data/TD-TC-018196.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL | business_scenario | request | TC-018198 |  | PASS | test_data/TD-TC-018198.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018284 |  | PASS | test_data/TD-TC-018284.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018285 |  | PASS | test_data/TD-TC-018285.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018286 |  | PASS | step 1: test_data/TD-TC-018286.step1.return.json; step 2: test_data/TD-TC-018286.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018287 |  | PASS | step 1: test_data/TD-TC-018287.step1.return.json; step 2: test_data/TD-TC-018287.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018288 |  | PASS | step 1: test_data/TD-TC-018288.step1.return.json; step 2: test_data/TD-TC-018288.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-018289 |  | PASS | test_data/TD-TC-018289.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-018296 |  | PASS | test_data/TD-TC-018296.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-018297 |  | PASS | test_data/TD-TC-018297.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-018298 |  | PASS | step 1: test_data/TD-TC-018298.step1.return.json; step 2: test_data/TD-TC-018298.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-018299 |  | PASS | step 1: test_data/TD-TC-018299.step1.return.json; step 2: test_data/TD-TC-018299.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-018300 |  | PASS | step 1: test_data/TD-TC-018300.step1.return.json; step 2: test_data/TD-TC-018300.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-018301 |  | PASS | test_data/TD-TC-018301.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MAGSTRIPE | business_scenario | request | TC-018277 |  | PASS | test_data/TD-TC-018277.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MAGSTRIPE | business_scenario | request | TC-018278 |  | PASS | test_data/TD-TC-018278.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MAGSTRIPE | business_scenario | request | TC-018279 |  | PASS | step 1: test_data/TD-TC-018279.step1.return.json; step 2: test_data/TD-TC-018279.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MAGSTRIPE | business_scenario | request | TC-018280 |  | PASS | step 1: test_data/TD-TC-018280.step1.return.json; step 2: test_data/TD-TC-018280.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MAGSTRIPE | business_scenario | request | TC-018281 |  | PASS | step 1: test_data/TD-TC-018281.step1.return.json; step 2: test_data/TD-TC-018281.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MAGSTRIPE | business_scenario | request | TC-018283 |  | PASS | step 1: test_data/TD-TC-018283.step1.return.json; step 2: test_data/TD-TC-018283.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MAGSTRIPE | business_scenario | request | TC-018303 |  | PASS | test_data/TD-TC-018303.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MAGSTRIPE | business_scenario | request | TC-018306 |  | PASS | test_data/TD-TC-018306.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MANUAL | business_scenario | request | TC-018290 |  | PASS | test_data/TD-TC-018290.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MANUAL | business_scenario | request | TC-018291 |  | PASS | test_data/TD-TC-018291.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MANUAL | business_scenario | request | TC-018292 |  | PASS | step 1: test_data/TD-TC-018292.step1.return.json; step 2: test_data/TD-TC-018292.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MANUAL | business_scenario | request | TC-018293 |  | PASS | step 1: test_data/TD-TC-018293.step1.return.json; step 2: test_data/TD-TC-018293.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MANUAL | business_scenario | request | TC-018294 |  | PASS | step 1: test_data/TD-TC-018294.step1.return.json; step 2: test_data/TD-TC-018294.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MANUAL | business_scenario | request | TC-018295 |  | PASS | test_data/TD-TC-018295.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6040BA9A | BUYPASS ATL105 WEX ISO Fleet | TS-ATL105-FLEET-WEX_ISO-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-6040BA9A — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 WEX ISO Fleet
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018243** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Magnetic Stripe — TC-018243 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018243.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018244** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Magnetic Stripe — TC-018244 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018244.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018245** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Magnetic Stripe — TC-018245 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018245.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018246** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Magnetic Stripe — TC-018246 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018246.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018246.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018246.step2.completion.json`
  - **TC-018247** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Magnetic Stripe — TC-018247 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018247.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018247.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018247.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-018247.step3.reversal.json`
  - **TC-018248** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Magnetic Stripe — TC-018248 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018248.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018248.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018248.step2.completion.json`
  - **TC-018249** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Magnetic Stripe — TC-018249 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018249.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018249.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018249.step2.completion.json`
  - **TC-018250** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Magnetic Stripe — TC-018250 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018250.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018250.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018250.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018250.step3.totals.json`
  - **TC-018251** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Magnetic Stripe — TC-018251 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018251.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018251.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018251.step2.totals.json`
  - **TC-018252** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Magnetic Stripe — TC-018252 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018252.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018252.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018252.step2.completion.json`
  - **TC-018253** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Magnetic Stripe — TC-018253 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018253.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018302** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Magnetic Stripe — TC-018302 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018302.json` — 5 segments, 42 elements (20 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018266** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Mobile Commerce Device — TC-018266 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018266.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018267** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Mobile Commerce Device — TC-018267 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018267.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018268** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Mobile Commerce Device — TC-018268 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018268.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018269** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Mobile Commerce Device — TC-018269 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018269.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018269.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018269.step2.completion.json`
  - **TC-018270** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Mobile Commerce Device — TC-018270 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018270.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018270.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018270.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-018270.step3.reversal.json`
  - **TC-018271** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Mobile Commerce Device — TC-018271 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018271.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018271.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018271.step2.completion.json`
  - **TC-018272** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Mobile Commerce Device — TC-018272 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018272.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018272.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018272.step2.completion.json`
  - **TC-018273** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Mobile Commerce Device — TC-018273 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018273.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018273.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018273.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018273.step3.totals.json`
  - **TC-018274** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Mobile Commerce Device — TC-018274 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018274.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018274.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018274.step2.totals.json`
  - **TC-018275** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Mobile Commerce Device — TC-018275 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018275.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018275.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018275.step2.completion.json`
  - **TC-018276** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Mobile Commerce Device — TC-018276 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018276.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018231** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Magnetic Stripe — TC-018231 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018231.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018232** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Magnetic Stripe — TC-018232 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018232.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018233** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Magnetic Stripe — TC-018233 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018233.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018234** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Magnetic Stripe — TC-018234 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018234.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018234.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018234.step2.completion.json`
  - **TC-018235** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Magnetic Stripe — TC-018235 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018235.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018235.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018235.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-018235.step3.reversal.json`
  - **TC-018236** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Magnetic Stripe — TC-018236 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018236.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018236.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018236.step2.completion.json`
  - **TC-018237** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Magnetic Stripe — TC-018237 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018237.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018237.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018237.step2.completion.json`
  - **TC-018238** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Magnetic Stripe — TC-018238 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018238.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018238.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018238.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018238.step3.totals.json`
  - **TC-018239** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Magnetic Stripe — TC-018239 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018239.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018239.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018239.step2.totals.json`
  - **TC-018241** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Magnetic Stripe — TC-018241 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018241.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018241.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018241.step2.completion.json`
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018305** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Magnetic Stripe — TC-018305 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018305.json` — 5 segments, 42 elements (19 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MANUAL** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018254** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Manual / Keyed — TC-018254 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018254.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018255** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Manual / Keyed — TC-018255 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018255.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3083` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018256** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Manual / Keyed — TC-018256 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018256.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018257** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Manual / Keyed — TC-018257 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018257.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018257.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018257.step2.completion.json`
  - **TC-018258** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Manual / Keyed — TC-018258 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018258.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018258.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018258.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-018258.step3.reversal.json`
  - **TC-018259** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Manual / Keyed — TC-018259 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018259.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018259.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018259.step2.completion.json`
  - **TC-018260** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Manual / Keyed — TC-018260 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018260.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018260.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018260.step2.completion.json`
  - **TC-018261** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Manual / Keyed — TC-018261 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018261.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018261.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018261.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018261.step3.totals.json`
  - **TC-018262** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Manual / Keyed — TC-018262 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018262.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018262.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018262.step2.totals.json`
  - **TC-018264** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Manual / Keyed — TC-018264 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018264.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-018264.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-018264.step2.completion.json`
  - **TC-018265** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Manual / Keyed — TC-018265 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018265.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018304** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Manual / Keyed — TC-018304 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018304.json` — 5 segments, 42 elements (20 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 081` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_ISO-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018135** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-018135 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018135.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018136** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-018136 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018136.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018138** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-018138 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018138.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018139** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-018139 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018139.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018140** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-018140 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018140.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018141** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-018141 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018141.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018143** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-018143 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018143.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018144** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-018144 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018144.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018149** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-018149 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018149.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018150** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-018150 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018150.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018151** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-018151 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018151.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018152** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-018152 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018152.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018155** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-018155 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018155.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018155.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018155.step2.reversal.json`
  - **TC-018156** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-018156 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018156.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018156.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-018156.step2.void.json`
  - **TC-018157** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-018157 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018157.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018157.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-018157.step2.split-tender.json`
  - **TC-018158** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-018158 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018158.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018158.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018158.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018158.step3.totals.json`
  - **TC-018159** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-018159 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018159.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018159.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018159.step2.totals.json`
  - **TC-018162** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-018162 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018162.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018163** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-018163 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018163.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018165** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-018165 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018165.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018199** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-018199 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018199.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018200** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-018200 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018200.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018202** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-018202 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018202.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018203** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-018203 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018203.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018204** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-018204 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018204.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018205** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-018205 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018205.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018207** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-018207 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018207.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018208** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-018208 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018208.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018213** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-018213 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018213.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018214** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-018214 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018214.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018215** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-018215 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018215.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018216** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-018216 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018216.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018219** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-018219 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018219.json` — 6 segments, 51 elements (24 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018220** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-018220 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018220.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018220.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018220.step2.reversal.json`
  - **TC-018221** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-018221 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018221.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018221.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-018221.step2.void.json`
  - **TC-018222** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-018222 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018222.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018222.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-018222.step2.split-tender.json`
  - **TC-018223** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-018223 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018223.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018223.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018223.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018223.step3.totals.json`
  - **TC-018224** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-018224 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018224.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018224.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018224.step2.totals.json`
  - **TC-018227** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-018227 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018227.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018228** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-018228 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018228.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018230** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-018230 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018230.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018094** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018094 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018094.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018095** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018095 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018095.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018097** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018097 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018097.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018098** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018098 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018098.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018099** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018099 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018099.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018100** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018100 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018100.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018102** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018102 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018102.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018103** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018103 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018103.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018109** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018109 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018109.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018110** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018110 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018110.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018111** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018111 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018111.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018112** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018112 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018112.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018113** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018113 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018113.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018116** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018116 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018116.json` — 5 segments, 52 elements (24 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018117** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018117 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018117.json` — 5 segments, 49 elements (21 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018118** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018118 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018118.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018118.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018118.step2.reversal.json`
  - **TC-018119** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018119 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018119.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018119.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-018119.step2.void.json`
  - **TC-018120** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018120 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018120.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018120.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-018120.step2.split-tender.json`
  - **TC-018121** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018121 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018121.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018121.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018121.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018121.step3.totals.json`
  - **TC-018122** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018122 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018122.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018122.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018122.step2.totals.json`
  - **TC-018126** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018126 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018126.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018128** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018128 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018128.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018129** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018129 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018129.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018130** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018130 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018130.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018131** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018131 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018131.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Z053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018132** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018132 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018132.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018133** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018133 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018133.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018134** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe — TC-018134 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018134.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018166** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed — TC-018166 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018166.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018167** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed — TC-018167 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018167.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0083` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018169** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed — TC-018169 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018169.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018170** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed — TC-018170 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018170.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018171** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed — TC-018171 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018171.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018172** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed — TC-018172 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018172.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018174** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed — TC-018174 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018174.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018175** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed — TC-018175 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018175.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018181** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed — TC-018181 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018181.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018182** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed — TC-018182 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018182.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018183** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed — TC-018183 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018183.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018184** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed — TC-018184 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018184.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018187** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed — TC-018187 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018187.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018188** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed — TC-018188 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018188.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018188.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018188.step2.reversal.json`
  - **TC-018189** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed — TC-018189 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018189.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018189.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-018189.step2.void.json`
  - **TC-018190** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed — TC-018190 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018190.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018190.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-018190.step2.split-tender.json`
  - **TC-018191** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed — TC-018191 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018191.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018191.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018191.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-018191.step3.totals.json`
  - **TC-018192** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed — TC-018192 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018192.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-018192.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018192.step2.totals.json`
  - **TC-018195** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed — TC-018195 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018195.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018196** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed — TC-018196 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018196.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018198** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed — TC-018198 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018198.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018284** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Magnetic Stripe — TC-018284 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018284.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018285** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Magnetic Stripe — TC-018285 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018285.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018286** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Magnetic Stripe — TC-018286 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018286.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018286.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018286.step2.reversal.json`
  - **TC-018287** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Magnetic Stripe — TC-018287 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018287.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018287.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018287.step2.reversal.json`
  - **TC-018288** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Magnetic Stripe — TC-018288 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018288.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018288.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018288.step2.totals.json`
  - **TC-018289** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Magnetic Stripe — TC-018289 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018289.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018296** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-018296 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018296.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018297** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-018297 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018297.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018298** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-018298 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018298.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018298.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018298.step2.reversal.json`
  - **TC-018299** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-018299 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018299.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018299.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018299.step2.reversal.json`
  - **TC-018300** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-018300 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018300.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018300.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018300.step2.totals.json`
  - **TC-018301** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-018301 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018301.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-RETURN-MAGSTRIPE** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018277** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Magnetic Stripe — TC-018277 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018277.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018278** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Magnetic Stripe — TC-018278 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018278.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-018279** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Magnetic Stripe — TC-018279 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018279.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018279.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018279.step2.reversal.json`
  - **TC-018280** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Magnetic Stripe — TC-018280 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018280.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018280.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018280.step2.reversal.json`
  - **TC-018281** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Magnetic Stripe — TC-018281 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018281.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018281.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018281.step2.totals.json`
  - **TC-018283** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Magnetic Stripe — TC-018283 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018283.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018283.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-018283.step2.void-return.json`
  - **TC-018303** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Magnetic Stripe — TC-018303 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018303.json` — 5 segments, 41 elements (19 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-018306** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Magnetic Stripe — TC-018306 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018306.json` — 5 segments, 41 elements (19 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 114` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_ISO-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-RETURN-MANUAL** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-018290** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Manual / Keyed — TC-018290 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018290.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018291** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Manual / Keyed — TC-018291 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018291.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7083` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-018292** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Manual / Keyed — TC-018292 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018292.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018292.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018292.step2.reversal.json`
  - **TC-018293** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Manual / Keyed — TC-018293 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018293.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018293.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-018293.step2.reversal.json`
  - **TC-018294** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Manual / Keyed — TC-018294 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018294.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-018294.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-018294.step2.totals.json`
  - **TC-018295** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Manual / Keyed — TC-018295 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-018295.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-WEX_ISO-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WEX_ISO-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 WEX ISO Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
