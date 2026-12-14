# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-d8eaee9f26` · Filter `full-atl105` · Selection `{"network": ["ACORMIDA_BP_PAYPOINT"], "platform": ["BUYPASS"], "program": ["FLEET"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:53:44.596509+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:53:45.939526+00:00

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
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010234 |  | PASS | test_data/TD-TC-010234.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010235 |  | PASS | test_data/TD-TC-010235.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010236 |  | PASS | test_data/TD-TC-010236.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010237 |  | PASS | step 1: test_data/TD-TC-010237.step1.auth-only.json; step 2: test_data/TD-TC-010237.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010238 |  | PASS | step 1: test_data/TD-TC-010238.step1.auth-only.json; step 2: test_data/TD-TC-010238.step2.completion.json; step 3: test_data/TD-TC-010238.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010239 |  | PASS | step 1: test_data/TD-TC-010239.step1.auth-only.json; step 2: test_data/TD-TC-010239.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010240 |  | PASS | step 1: test_data/TD-TC-010240.step1.auth-only.json; step 2: test_data/TD-TC-010240.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010241 |  | PASS | step 1: test_data/TD-TC-010241.step1.auth-only.json; step 2: test_data/TD-TC-010241.step2.completion.json; step 3: test_data/TD-TC-010241.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010242 |  | PASS | step 1: test_data/TD-TC-010242.step1.auth-only.json; step 2: test_data/TD-TC-010242.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010243 |  | PASS | step 1: test_data/TD-TC-010243.step1.auth-only.json; step 2: test_data/TD-TC-010243.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010244 |  | PASS | test_data/TD-TC-010244.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010293 |  | PASS | test_data/TD-TC-010293.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010257 |  | PASS | test_data/TD-TC-010257.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010258 |  | PASS | test_data/TD-TC-010258.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010259 |  | PASS | test_data/TD-TC-010259.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010260 |  | PASS | step 1: test_data/TD-TC-010260.step1.auth-only.json; step 2: test_data/TD-TC-010260.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010261 |  | PASS | step 1: test_data/TD-TC-010261.step1.auth-only.json; step 2: test_data/TD-TC-010261.step2.completion.json; step 3: test_data/TD-TC-010261.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010262 |  | PASS | step 1: test_data/TD-TC-010262.step1.auth-only.json; step 2: test_data/TD-TC-010262.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010263 |  | PASS | step 1: test_data/TD-TC-010263.step1.auth-only.json; step 2: test_data/TD-TC-010263.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010264 |  | PASS | step 1: test_data/TD-TC-010264.step1.auth-only.json; step 2: test_data/TD-TC-010264.step2.completion.json; step 3: test_data/TD-TC-010264.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010265 |  | PASS | step 1: test_data/TD-TC-010265.step1.auth-only.json; step 2: test_data/TD-TC-010265.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010266 |  | PASS | step 1: test_data/TD-TC-010266.step1.auth-only.json; step 2: test_data/TD-TC-010266.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-010267 |  | PASS | test_data/TD-TC-010267.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010222 |  | PASS | test_data/TD-TC-010222.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010223 |  | PASS | test_data/TD-TC-010223.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010224 |  | PASS | test_data/TD-TC-010224.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010225 |  | PASS | step 1: test_data/TD-TC-010225.step1.auth-only.json; step 2: test_data/TD-TC-010225.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010226 |  | PASS | step 1: test_data/TD-TC-010226.step1.auth-only.json; step 2: test_data/TD-TC-010226.step2.completion.json; step 3: test_data/TD-TC-010226.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010227 |  | PASS | step 1: test_data/TD-TC-010227.step1.auth-only.json; step 2: test_data/TD-TC-010227.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010228 |  | PASS | step 1: test_data/TD-TC-010228.step1.auth-only.json; step 2: test_data/TD-TC-010228.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010229 |  | PASS | step 1: test_data/TD-TC-010229.step1.auth-only.json; step 2: test_data/TD-TC-010229.step2.completion.json; step 3: test_data/TD-TC-010229.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010230 |  | PASS | step 1: test_data/TD-TC-010230.step1.auth-only.json; step 2: test_data/TD-TC-010230.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-010232 |  | PASS | step 1: test_data/TD-TC-010232.step1.auth-only.json; step 2: test_data/TD-TC-010232.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request | TC-010296 |  | PASS | test_data/TD-TC-010296.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-010245 |  | PASS | test_data/TD-TC-010245.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-010246 |  | PASS | test_data/TD-TC-010246.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-010247 |  | PASS | test_data/TD-TC-010247.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-010248 |  | PASS | step 1: test_data/TD-TC-010248.step1.auth-only.json; step 2: test_data/TD-TC-010248.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-010249 |  | PASS | step 1: test_data/TD-TC-010249.step1.auth-only.json; step 2: test_data/TD-TC-010249.step2.completion.json; step 3: test_data/TD-TC-010249.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-010250 |  | PASS | step 1: test_data/TD-TC-010250.step1.auth-only.json; step 2: test_data/TD-TC-010250.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-010251 |  | PASS | step 1: test_data/TD-TC-010251.step1.auth-only.json; step 2: test_data/TD-TC-010251.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-010252 |  | PASS | step 1: test_data/TD-TC-010252.step1.auth-only.json; step 2: test_data/TD-TC-010252.step2.completion.json; step 3: test_data/TD-TC-010252.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-010253 |  | PASS | step 1: test_data/TD-TC-010253.step1.auth-only.json; step 2: test_data/TD-TC-010253.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-010255 |  | PASS | step 1: test_data/TD-TC-010255.step1.auth-only.json; step 2: test_data/TD-TC-010255.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MANUAL | business_scenario | request | TC-010256 |  | PASS | test_data/TD-TC-010256.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request | TC-010295 |  | PASS | test_data/TD-TC-010295.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010126 |  | PASS | test_data/TD-TC-010126.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010127 |  | PASS | test_data/TD-TC-010127.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010129 |  | PASS | test_data/TD-TC-010129.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010130 |  | PASS | test_data/TD-TC-010130.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010131 |  | PASS | test_data/TD-TC-010131.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010132 |  | PASS | test_data/TD-TC-010132.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010134 |  | PASS | test_data/TD-TC-010134.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010135 |  | PASS | test_data/TD-TC-010135.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010140 |  | PASS | test_data/TD-TC-010140.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010141 |  | PASS | test_data/TD-TC-010141.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010142 |  | PASS | test_data/TD-TC-010142.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010143 |  | PASS | test_data/TD-TC-010143.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010146 |  | PASS | step 1: test_data/TD-TC-010146.step1.purchase.json; step 2: test_data/TD-TC-010146.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010147 |  | PASS | step 1: test_data/TD-TC-010147.step1.purchase.json; step 2: test_data/TD-TC-010147.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010148 |  | PASS | step 1: test_data/TD-TC-010148.step1.purchase.json; step 2: test_data/TD-TC-010148.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010149 |  | PASS | step 1: test_data/TD-TC-010149.step1.purchase.json; step 2: test_data/TD-TC-010149.step2.reversal.json; step 3: test_data/TD-TC-010149.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010150 |  | PASS | step 1: test_data/TD-TC-010150.step1.purchase.json; step 2: test_data/TD-TC-010150.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010153 |  | PASS | test_data/TD-TC-010153.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010154 |  | PASS | test_data/TD-TC-010154.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010156 |  | PASS | test_data/TD-TC-010156.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010190 |  | PASS | test_data/TD-TC-010190.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010191 |  | PASS | test_data/TD-TC-010191.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010193 |  | PASS | test_data/TD-TC-010193.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010194 |  | PASS | test_data/TD-TC-010194.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010195 |  | PASS | test_data/TD-TC-010195.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010196 |  | PASS | test_data/TD-TC-010196.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010198 |  | PASS | test_data/TD-TC-010198.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010199 |  | PASS | test_data/TD-TC-010199.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010204 |  | PASS | test_data/TD-TC-010204.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010205 |  | PASS | test_data/TD-TC-010205.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010206 |  | PASS | test_data/TD-TC-010206.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010207 |  | PASS | test_data/TD-TC-010207.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010210 |  | PASS | test_data/TD-TC-010210.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010211 |  | PASS | step 1: test_data/TD-TC-010211.step1.purchase.json; step 2: test_data/TD-TC-010211.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010212 |  | PASS | step 1: test_data/TD-TC-010212.step1.purchase.json; step 2: test_data/TD-TC-010212.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010213 |  | PASS | step 1: test_data/TD-TC-010213.step1.purchase.json; step 2: test_data/TD-TC-010213.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010214 |  | PASS | step 1: test_data/TD-TC-010214.step1.purchase.json; step 2: test_data/TD-TC-010214.step2.reversal.json; step 3: test_data/TD-TC-010214.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010215 |  | PASS | step 1: test_data/TD-TC-010215.step1.purchase.json; step 2: test_data/TD-TC-010215.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010218 |  | PASS | test_data/TD-TC-010218.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010219 |  | PASS | test_data/TD-TC-010219.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-010221 |  | PASS | test_data/TD-TC-010221.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010085 |  | PASS | test_data/TD-TC-010085.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010086 |  | PASS | test_data/TD-TC-010086.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010088 |  | PASS | test_data/TD-TC-010088.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010089 |  | PASS | test_data/TD-TC-010089.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010090 |  | PASS | test_data/TD-TC-010090.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010091 |  | PASS | test_data/TD-TC-010091.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010093 |  | PASS | test_data/TD-TC-010093.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010094 |  | PASS | test_data/TD-TC-010094.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010100 |  | PASS | test_data/TD-TC-010100.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010101 |  | PASS | test_data/TD-TC-010101.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010102 |  | PASS | test_data/TD-TC-010102.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010103 |  | PASS | test_data/TD-TC-010103.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010104 |  | PASS | test_data/TD-TC-010104.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010107 |  | PASS | test_data/TD-TC-010107.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010108 |  | PASS | test_data/TD-TC-010108.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010109 |  | PASS | step 1: test_data/TD-TC-010109.step1.purchase.json; step 2: test_data/TD-TC-010109.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010110 |  | PASS | step 1: test_data/TD-TC-010110.step1.purchase.json; step 2: test_data/TD-TC-010110.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010111 |  | PASS | step 1: test_data/TD-TC-010111.step1.purchase.json; step 2: test_data/TD-TC-010111.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010112 |  | PASS | step 1: test_data/TD-TC-010112.step1.purchase.json; step 2: test_data/TD-TC-010112.step2.reversal.json; step 3: test_data/TD-TC-010112.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010113 |  | PASS | step 1: test_data/TD-TC-010113.step1.purchase.json; step 2: test_data/TD-TC-010113.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010117 |  | PASS | test_data/TD-TC-010117.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010119 |  | PASS | test_data/TD-TC-010119.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010120 |  | PASS | test_data/TD-TC-010120.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010121 |  | PASS | test_data/TD-TC-010121.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010122 |  | PASS | test_data/TD-TC-010122.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010123 |  | PASS | test_data/TD-TC-010123.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010124 |  | PASS | test_data/TD-TC-010124.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-010125 |  | PASS | test_data/TD-TC-010125.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-010157 |  | PASS | test_data/TD-TC-010157.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-010158 |  | PASS | test_data/TD-TC-010158.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-010160 |  | PASS | test_data/TD-TC-010160.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-010161 |  | PASS | test_data/TD-TC-010161.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-010162 |  | PASS | test_data/TD-TC-010162.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-010163 |  | PASS | test_data/TD-TC-010163.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-010165 |  | PASS | test_data/TD-TC-010165.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-010166 |  | PASS | test_data/TD-TC-010166.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-010172 |  | PASS | test_data/TD-TC-010172.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-010173 |  | PASS | test_data/TD-TC-010173.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-010174 |  | PASS | test_data/TD-TC-010174.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-010175 |  | PASS | test_data/TD-TC-010175.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-010178 |  | PASS | test_data/TD-TC-010178.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-010179 |  | PASS | step 1: test_data/TD-TC-010179.step1.purchase.json; step 2: test_data/TD-TC-010179.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-010180 |  | PASS | step 1: test_data/TD-TC-010180.step1.purchase.json; step 2: test_data/TD-TC-010180.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-010181 |  | PASS | step 1: test_data/TD-TC-010181.step1.purchase.json; step 2: test_data/TD-TC-010181.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-010182 |  | PASS | step 1: test_data/TD-TC-010182.step1.purchase.json; step 2: test_data/TD-TC-010182.step2.reversal.json; step 3: test_data/TD-TC-010182.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-010183 |  | PASS | step 1: test_data/TD-TC-010183.step1.purchase.json; step 2: test_data/TD-TC-010183.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-010186 |  | PASS | test_data/TD-TC-010186.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-010187 |  | PASS | test_data/TD-TC-010187.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL | business_scenario | request | TC-010189 |  | PASS | test_data/TD-TC-010189.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010275 |  | PASS | test_data/TD-TC-010275.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010276 |  | PASS | test_data/TD-TC-010276.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010277 |  | PASS | step 1: test_data/TD-TC-010277.step1.return.json; step 2: test_data/TD-TC-010277.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010278 |  | PASS | step 1: test_data/TD-TC-010278.step1.return.json; step 2: test_data/TD-TC-010278.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010279 |  | PASS | step 1: test_data/TD-TC-010279.step1.return.json; step 2: test_data/TD-TC-010279.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-010280 |  | PASS | test_data/TD-TC-010280.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-010287 |  | PASS | test_data/TD-TC-010287.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-010288 |  | PASS | test_data/TD-TC-010288.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-010289 |  | PASS | step 1: test_data/TD-TC-010289.step1.return.json; step 2: test_data/TD-TC-010289.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-010290 |  | PASS | step 1: test_data/TD-TC-010290.step1.return.json; step 2: test_data/TD-TC-010290.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-010291 |  | PASS | step 1: test_data/TD-TC-010291.step1.return.json; step 2: test_data/TD-TC-010291.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-010292 |  | PASS | test_data/TD-TC-010292.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-010268 |  | PASS | test_data/TD-TC-010268.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-010269 |  | PASS | test_data/TD-TC-010269.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-010270 |  | PASS | step 1: test_data/TD-TC-010270.step1.return.json; step 2: test_data/TD-TC-010270.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-010271 |  | PASS | step 1: test_data/TD-TC-010271.step1.return.json; step 2: test_data/TD-TC-010271.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-010272 |  | PASS | step 1: test_data/TD-TC-010272.step1.return.json; step 2: test_data/TD-TC-010272.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-010274 |  | PASS | step 1: test_data/TD-TC-010274.step1.return.json; step 2: test_data/TD-TC-010274.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-010294 |  | PASS | test_data/TD-TC-010294.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MAGSTRIPE | business_scenario | request | TC-010297 |  | PASS | test_data/TD-TC-010297.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MANUAL | business_scenario | request | TC-010281 |  | PASS | test_data/TD-TC-010281.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MANUAL | business_scenario | request | TC-010282 |  | PASS | test_data/TD-TC-010282.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MANUAL | business_scenario | request | TC-010283 |  | PASS | step 1: test_data/TD-TC-010283.step1.return.json; step 2: test_data/TD-TC-010283.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MANUAL | business_scenario | request | TC-010284 |  | PASS | step 1: test_data/TD-TC-010284.step1.return.json; step 2: test_data/TD-TC-010284.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MANUAL | business_scenario | request | TC-010285 |  | PASS | step 1: test_data/TD-TC-010285.step1.return.json; step 2: test_data/TD-TC-010285.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MANUAL | business_scenario | request | TC-010286 |  | PASS | test_data/TD-TC-010286.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-CA64E59A | BUYPASS ATL105 Acormida (BP PayPoint) Fleet | TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-CA64E59A — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Acormida (BP PayPoint) Fleet
Segment `UNMAPPED` · Source page 511 · Derivation `business_requirement`

- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010234** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe — TC-010234 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010234.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010235** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe — TC-010235 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010235.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010236** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe — TC-010236 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010236.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010237** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe — TC-010237 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010237.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010237.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010237.step2.completion.json`
  - **TC-010238** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe — TC-010238 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010238.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010238.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010238.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-010238.step3.reversal.json`
  - **TC-010239** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe — TC-010239 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010239.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010239.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010239.step2.completion.json`
  - **TC-010240** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe — TC-010240 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010240.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010240.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010240.step2.completion.json`
  - **TC-010241** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe — TC-010241 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010241.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010241.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010241.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010241.step3.totals.json`
  - **TC-010242** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe — TC-010242 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010242.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010242.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010242.step2.totals.json`
  - **TC-010243** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe — TC-010243 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010243.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010243.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010243.step2.completion.json`
  - **TC-010244** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe — TC-010244 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010244.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010293** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe — TC-010293 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010293.json` — 5 segments, 42 elements (20 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010257** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010257 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010257.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010258** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010258 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010258.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010259** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010259 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010259.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010260** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010260 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010260.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010260.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010260.step2.completion.json`
  - **TC-010261** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010261 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010261.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010261.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010261.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-010261.step3.reversal.json`
  - **TC-010262** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010262 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010262.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010262.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010262.step2.completion.json`
  - **TC-010263** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010263 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010263.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010263.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010263.step2.completion.json`
  - **TC-010264** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010264 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010264.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010264.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010264.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010264.step3.totals.json`
  - **TC-010265** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010265 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010265.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010265.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010265.step2.totals.json`
  - **TC-010266** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010266 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010266.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010266.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010266.step2.completion.json`
  - **TC-010267** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device — TC-010267 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010267.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010222** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Magnetic Stripe — TC-010222 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010222.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010223** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Magnetic Stripe — TC-010223 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010223.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010224** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Magnetic Stripe — TC-010224 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010224.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010225** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Magnetic Stripe — TC-010225 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010225.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010225.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010225.step2.completion.json`
  - **TC-010226** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Magnetic Stripe — TC-010226 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010226.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010226.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010226.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-010226.step3.reversal.json`
  - **TC-010227** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Magnetic Stripe — TC-010227 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010227.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010227.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010227.step2.completion.json`
  - **TC-010228** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Magnetic Stripe — TC-010228 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010228.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010228.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010228.step2.completion.json`
  - **TC-010229** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Magnetic Stripe — TC-010229 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010229.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010229.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010229.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010229.step3.totals.json`
  - **TC-010230** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Magnetic Stripe — TC-010230 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010230.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010230.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010230.step2.totals.json`
  - **TC-010232** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Magnetic Stripe — TC-010232 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010232.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010232.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010232.step2.completion.json`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010296** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Magnetic Stripe — TC-010296 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010296.json` — 5 segments, 42 elements (19 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MANUAL** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010245** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Manual / Keyed — TC-010245 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010245.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010246** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Manual / Keyed — TC-010246 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010246.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3083` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010247** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Manual / Keyed — TC-010247 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010247.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010248** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Manual / Keyed — TC-010248 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010248.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010248.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010248.step2.completion.json`
  - **TC-010249** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Manual / Keyed — TC-010249 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010249.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010249.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010249.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-010249.step3.reversal.json`
  - **TC-010250** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Manual / Keyed — TC-010250 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010250.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010250.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010250.step2.completion.json`
  - **TC-010251** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Manual / Keyed — TC-010251 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010251.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010251.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010251.step2.completion.json`
  - **TC-010252** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Manual / Keyed — TC-010252 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010252.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010252.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010252.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010252.step3.totals.json`
  - **TC-010253** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Manual / Keyed — TC-010253 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010253.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010253.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010253.step2.totals.json`
  - **TC-010255** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Manual / Keyed — TC-010255 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010255.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-010255.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-010255.step2.completion.json`
  - **TC-010256** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Manual / Keyed — TC-010256 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010256.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010295** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Manual / Keyed — TC-010295 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010295.json` — 5 segments, 42 elements (20 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 081` (spec_derived, pNone)
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010126** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010126 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010126.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010127** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010127 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010127.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010129** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010129 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010129.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010130** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010130 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010130.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010131** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010131 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010131.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010132** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010132 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010132.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010134** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010134 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010134.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010135** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010135 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010135.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010140** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010140 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010140.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010141** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010141 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010141.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010142** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010142 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010142.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010143** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010143 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010143.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010146** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010146 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010146.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010146.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010146.step2.reversal.json`
  - **TC-010147** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010147 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010147.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010147.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-010147.step2.void.json`
  - **TC-010148** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010148 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010148.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010148.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-010148.step2.split-tender.json`
  - **TC-010149** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010149 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010149.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010149.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010149.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010149.step3.totals.json`
  - **TC-010150** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010150 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010150.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010150.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010150.step2.totals.json`
  - **TC-010153** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010153 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010153.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010154** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010154 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010154.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010156** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-010156 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010156.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010190** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010190 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010190.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010191** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010191 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010191.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010193** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010193 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010193.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010194** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010194 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010194.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010195** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010195 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010195.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010196** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010196 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010196.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010198** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010198 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010198.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010199** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010199 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010199.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010204** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010204 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010204.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010205** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010205 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010205.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010206** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010206 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010206.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010207** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010207 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010207.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010210** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010210 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010210.json` — 6 segments, 51 elements (24 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010211** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010211 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010211.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010211.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010211.step2.reversal.json`
  - **TC-010212** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010212 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010212.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010212.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-010212.step2.void.json`
  - **TC-010213** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010213 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010213.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010213.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-010213.step2.split-tender.json`
  - **TC-010214** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010214 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010214.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010214.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010214.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010214.step3.totals.json`
  - **TC-010215** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010215 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010215.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010215.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010215.step2.totals.json`
  - **TC-010218** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010218 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010218.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010219** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010219 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010219.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010221** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-010221 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010221.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010085** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010085 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010085.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010086** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010086 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010086.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010088** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010088 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010088.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010089** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010089 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010089.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010090** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010090 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010090.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010091** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010091 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010091.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010093** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010093 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010093.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010094** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010094 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010094.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010100** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010100 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010100.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010101** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010101 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010101.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010102** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010102 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010102.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010103** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010103 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010103.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010104** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010104 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010104.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010107** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010107 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010107.json` — 5 segments, 52 elements (24 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010108** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010108 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010108.json` — 5 segments, 49 elements (21 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010109** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010109 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010109.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010109.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010109.step2.reversal.json`
  - **TC-010110** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010110 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010110.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010110.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-010110.step2.void.json`
  - **TC-010111** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010111 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010111.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010111.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-010111.step2.split-tender.json`
  - **TC-010112** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010112 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010112.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010112.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010112.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010112.step3.totals.json`
  - **TC-010113** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010113 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010113.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010113.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010113.step2.totals.json`
  - **TC-010117** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010117 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010117.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010119** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010119 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010119.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010120** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010120 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010120.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010121** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010121 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010121.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010122** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010122 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010122.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Z053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010123** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010123 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010123.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010124** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010124 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010124.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010125** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe — TC-010125 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010125.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010157** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-010157 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010157.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010158** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-010158 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010158.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0083` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010160** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-010160 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010160.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010161** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-010161 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010161.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010162** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-010162 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010162.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010163** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-010163 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010163.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010165** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-010165 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010165.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010166** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-010166 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010166.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010172** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-010172 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010172.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010173** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-010173 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010173.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010174** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-010174 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010174.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010175** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-010175 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010175.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010178** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-010178 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010178.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010179** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-010179 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010179.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010179.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010179.step2.reversal.json`
  - **TC-010180** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-010180 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010180.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010180.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-010180.step2.void.json`
  - **TC-010181** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-010181 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010181.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010181.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-010181.step2.split-tender.json`
  - **TC-010182** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-010182 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010182.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010182.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010182.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-010182.step3.totals.json`
  - **TC-010183** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-010183 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010183.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-010183.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010183.step2.totals.json`
  - **TC-010186** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-010186 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010186.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010187** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-010187 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010187.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010189** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed — TC-010189 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010189.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010275** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe — TC-010275 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010275.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010276** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe — TC-010276 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010276.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010277** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe — TC-010277 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010277.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010277.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010277.step2.reversal.json`
  - **TC-010278** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe — TC-010278 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010278.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010278.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010278.step2.reversal.json`
  - **TC-010279** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe — TC-010279 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010279.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010279.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010279.step2.totals.json`
  - **TC-010280** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe — TC-010280 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010280.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010287** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-010287 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010287.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010288** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-010288 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010288.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010289** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-010289 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010289.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010289.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010289.step2.reversal.json`
  - **TC-010290** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-010290 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010290.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010290.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010290.step2.reversal.json`
  - **TC-010291** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-010291 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010291.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010291.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010291.step2.totals.json`
  - **TC-010292** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-010292 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010292.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MAGSTRIPE** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010268** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe — TC-010268 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010268.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010269** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe — TC-010269 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010269.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-010270** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe — TC-010270 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010270.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010270.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010270.step2.reversal.json`
  - **TC-010271** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe — TC-010271 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010271.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010271.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010271.step2.reversal.json`
  - **TC-010272** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe — TC-010272 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010272.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010272.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010272.step2.totals.json`
  - **TC-010274** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe — TC-010274 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010274.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010274.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-010274.step2.void-return.json`
  - **TC-010294** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe — TC-010294 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010294.json` — 5 segments, 41 elements (19 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-010297** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe — TC-010297 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010297.json` — 5 segments, 41 elements (19 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 114` (spec_derived, pNone)
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MANUAL** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-010281** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Manual / Keyed — TC-010281 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010281.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010282** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Manual / Keyed — TC-010282 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010282.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7083` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-010283** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Manual / Keyed — TC-010283 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010283.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010283.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010283.step2.reversal.json`
  - **TC-010284** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Manual / Keyed — TC-010284 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010284.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010284.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-010284.step2.reversal.json`
  - **TC-010285** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Manual / Keyed — TC-010285 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010285.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-010285.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-010285.step2.totals.json`
  - **TC-010286** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Manual / Keyed — TC-010286 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-010286.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-ACORMIDA_BP_PAYPOINT-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Acormida (BP PayPoint) Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
