# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-dcc5515134` · Filter `full-atl105` · Selection `{"network": ["BUYPASS"], "platform": ["BUYPASS"], "program": ["FLEET"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:28:48.709886+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:28:50.192254+00:00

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
| Total scenarios / test cases | 88 / 150 |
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
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006284 |  | PASS | test_data/TD-TC-006284.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006285 |  | PASS | test_data/TD-TC-006285.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006286 |  | PASS | step 1: test_data/TD-TC-006286.step1.auth-only.json; step 2: test_data/TD-TC-006286.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006287 |  | PASS | step 1: test_data/TD-TC-006287.step1.auth-only.json; step 2: test_data/TD-TC-006287.step2.completion.json; step 3: test_data/TD-TC-006287.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006288 |  | PASS | step 1: test_data/TD-TC-006288.step1.auth-only.json; step 2: test_data/TD-TC-006288.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006289 |  | PASS | step 1: test_data/TD-TC-006289.step1.auth-only.json; step 2: test_data/TD-TC-006289.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006290 |  | PASS | step 1: test_data/TD-TC-006290.step1.auth-only.json; step 2: test_data/TD-TC-006290.step2.completion.json; step 3: test_data/TD-TC-006290.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006291 |  | PASS | step 1: test_data/TD-TC-006291.step1.auth-only.json; step 2: test_data/TD-TC-006291.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006292 |  | PASS | step 1: test_data/TD-TC-006292.step1.auth-only.json; step 2: test_data/TD-TC-006292.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006293 |  | PASS | test_data/TD-TC-006293.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006336 |  | PASS | test_data/TD-TC-006336.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006305 |  | PASS | test_data/TD-TC-006305.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006306 |  | PASS | test_data/TD-TC-006306.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006307 |  | PASS | step 1: test_data/TD-TC-006307.step1.auth-only.json; step 2: test_data/TD-TC-006307.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006308 |  | PASS | step 1: test_data/TD-TC-006308.step1.auth-only.json; step 2: test_data/TD-TC-006308.step2.completion.json; step 3: test_data/TD-TC-006308.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006309 |  | PASS | step 1: test_data/TD-TC-006309.step1.auth-only.json; step 2: test_data/TD-TC-006309.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006310 |  | PASS | step 1: test_data/TD-TC-006310.step1.auth-only.json; step 2: test_data/TD-TC-006310.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006311 |  | PASS | step 1: test_data/TD-TC-006311.step1.auth-only.json; step 2: test_data/TD-TC-006311.step2.completion.json; step 3: test_data/TD-TC-006311.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006312 |  | PASS | step 1: test_data/TD-TC-006312.step1.auth-only.json; step 2: test_data/TD-TC-006312.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006313 |  | PASS | step 1: test_data/TD-TC-006313.step1.auth-only.json; step 2: test_data/TD-TC-006313.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-006314 |  | PASS | test_data/TD-TC-006314.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006273 |  | PASS | test_data/TD-TC-006273.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006274 |  | PASS | test_data/TD-TC-006274.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006275 |  | PASS | step 1: test_data/TD-TC-006275.step1.auth-only.json; step 2: test_data/TD-TC-006275.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006276 |  | PASS | step 1: test_data/TD-TC-006276.step1.auth-only.json; step 2: test_data/TD-TC-006276.step2.completion.json; step 3: test_data/TD-TC-006276.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006277 |  | PASS | step 1: test_data/TD-TC-006277.step1.auth-only.json; step 2: test_data/TD-TC-006277.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006278 |  | PASS | step 1: test_data/TD-TC-006278.step1.auth-only.json; step 2: test_data/TD-TC-006278.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006279 |  | PASS | step 1: test_data/TD-TC-006279.step1.auth-only.json; step 2: test_data/TD-TC-006279.step2.completion.json; step 3: test_data/TD-TC-006279.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006280 |  | PASS | step 1: test_data/TD-TC-006280.step1.auth-only.json; step 2: test_data/TD-TC-006280.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-006282 |  | PASS | step 1: test_data/TD-TC-006282.step1.auth-only.json; step 2: test_data/TD-TC-006282.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request | TC-006339 |  | PASS | test_data/TD-TC-006339.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MANUAL | business_scenario | request | TC-006294 |  | PASS | test_data/TD-TC-006294.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MANUAL | business_scenario | request | TC-006295 |  | PASS | test_data/TD-TC-006295.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MANUAL | business_scenario | request | TC-006296 |  | PASS | step 1: test_data/TD-TC-006296.step1.auth-only.json; step 2: test_data/TD-TC-006296.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MANUAL | business_scenario | request | TC-006297 |  | PASS | step 1: test_data/TD-TC-006297.step1.auth-only.json; step 2: test_data/TD-TC-006297.step2.completion.json; step 3: test_data/TD-TC-006297.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MANUAL | business_scenario | request | TC-006298 |  | PASS | step 1: test_data/TD-TC-006298.step1.auth-only.json; step 2: test_data/TD-TC-006298.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MANUAL | business_scenario | request | TC-006299 |  | PASS | step 1: test_data/TD-TC-006299.step1.auth-only.json; step 2: test_data/TD-TC-006299.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MANUAL | business_scenario | request | TC-006300 |  | PASS | step 1: test_data/TD-TC-006300.step1.auth-only.json; step 2: test_data/TD-TC-006300.step2.completion.json; step 3: test_data/TD-TC-006300.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MANUAL | business_scenario | request | TC-006301 |  | PASS | step 1: test_data/TD-TC-006301.step1.auth-only.json; step 2: test_data/TD-TC-006301.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MANUAL | business_scenario | request | TC-006303 |  | PASS | step 1: test_data/TD-TC-006303.step1.auth-only.json; step 2: test_data/TD-TC-006303.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MANUAL | business_scenario | request | TC-006304 |  | PASS | test_data/TD-TC-006304.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request | TC-006338 |  | PASS | test_data/TD-TC-006338.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006180 |  | PASS | test_data/TD-TC-006180.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006182 |  | PASS | test_data/TD-TC-006182.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006183 |  | PASS | test_data/TD-TC-006183.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006184 |  | PASS | test_data/TD-TC-006184.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006185 |  | PASS | test_data/TD-TC-006185.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006187 |  | PASS | test_data/TD-TC-006187.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006188 |  | PASS | test_data/TD-TC-006188.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006193 |  | PASS | test_data/TD-TC-006193.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006194 |  | PASS | test_data/TD-TC-006194.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006195 |  | PASS | test_data/TD-TC-006195.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006196 |  | PASS | test_data/TD-TC-006196.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006199 |  | PASS | step 1: test_data/TD-TC-006199.step1.purchase.json; step 2: test_data/TD-TC-006199.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006200 |  | PASS | step 1: test_data/TD-TC-006200.step1.purchase.json; step 2: test_data/TD-TC-006200.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006201 |  | PASS | step 1: test_data/TD-TC-006201.step1.purchase.json; step 2: test_data/TD-TC-006201.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006202 |  | PASS | step 1: test_data/TD-TC-006202.step1.purchase.json; step 2: test_data/TD-TC-006202.step2.reversal.json; step 3: test_data/TD-TC-006202.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006203 |  | PASS | step 1: test_data/TD-TC-006203.step1.purchase.json; step 2: test_data/TD-TC-006203.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006206 |  | PASS | test_data/TD-TC-006206.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006207 |  | PASS | test_data/TD-TC-006207.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006209 |  | PASS | test_data/TD-TC-006209.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006242 |  | PASS | test_data/TD-TC-006242.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006244 |  | PASS | test_data/TD-TC-006244.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006245 |  | PASS | test_data/TD-TC-006245.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006246 |  | PASS | test_data/TD-TC-006246.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006247 |  | PASS | test_data/TD-TC-006247.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006249 |  | PASS | test_data/TD-TC-006249.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006250 |  | PASS | test_data/TD-TC-006250.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006255 |  | PASS | test_data/TD-TC-006255.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006256 |  | PASS | test_data/TD-TC-006256.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006257 |  | PASS | test_data/TD-TC-006257.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006258 |  | PASS | test_data/TD-TC-006258.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006261 |  | PASS | test_data/TD-TC-006261.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006262 |  | PASS | step 1: test_data/TD-TC-006262.step1.purchase.json; step 2: test_data/TD-TC-006262.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006263 |  | PASS | step 1: test_data/TD-TC-006263.step1.purchase.json; step 2: test_data/TD-TC-006263.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006264 |  | PASS | step 1: test_data/TD-TC-006264.step1.purchase.json; step 2: test_data/TD-TC-006264.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006265 |  | PASS | step 1: test_data/TD-TC-006265.step1.purchase.json; step 2: test_data/TD-TC-006265.step2.reversal.json; step 3: test_data/TD-TC-006265.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006266 |  | PASS | step 1: test_data/TD-TC-006266.step1.purchase.json; step 2: test_data/TD-TC-006266.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006269 |  | PASS | test_data/TD-TC-006269.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006270 |  | PASS | test_data/TD-TC-006270.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-006272 |  | PASS | test_data/TD-TC-006272.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006140 |  | PASS | test_data/TD-TC-006140.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006142 |  | PASS | test_data/TD-TC-006142.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006143 |  | PASS | test_data/TD-TC-006143.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006144 |  | PASS | test_data/TD-TC-006144.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006145 |  | PASS | test_data/TD-TC-006145.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006147 |  | PASS | test_data/TD-TC-006147.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006148 |  | PASS | test_data/TD-TC-006148.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006154 |  | PASS | test_data/TD-TC-006154.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006155 |  | PASS | test_data/TD-TC-006155.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006156 |  | PASS | test_data/TD-TC-006156.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006157 |  | PASS | test_data/TD-TC-006157.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006158 |  | PASS | test_data/TD-TC-006158.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006161 |  | PASS | test_data/TD-TC-006161.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006162 |  | PASS | test_data/TD-TC-006162.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006163 |  | PASS | step 1: test_data/TD-TC-006163.step1.purchase.json; step 2: test_data/TD-TC-006163.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006164 |  | PASS | step 1: test_data/TD-TC-006164.step1.purchase.json; step 2: test_data/TD-TC-006164.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006165 |  | PASS | step 1: test_data/TD-TC-006165.step1.purchase.json; step 2: test_data/TD-TC-006165.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006166 |  | PASS | step 1: test_data/TD-TC-006166.step1.purchase.json; step 2: test_data/TD-TC-006166.step2.reversal.json; step 3: test_data/TD-TC-006166.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006167 |  | PASS | step 1: test_data/TD-TC-006167.step1.purchase.json; step 2: test_data/TD-TC-006167.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006171 |  | PASS | test_data/TD-TC-006171.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006173 |  | PASS | test_data/TD-TC-006173.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006174 |  | PASS | test_data/TD-TC-006174.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006175 |  | PASS | test_data/TD-TC-006175.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006176 |  | PASS | test_data/TD-TC-006176.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006177 |  | PASS | test_data/TD-TC-006177.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006178 |  | PASS | test_data/TD-TC-006178.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-006179 |  | PASS | test_data/TD-TC-006179.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL | business_scenario | request | TC-006210 |  | PASS | test_data/TD-TC-006210.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL | business_scenario | request | TC-006212 |  | PASS | test_data/TD-TC-006212.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL | business_scenario | request | TC-006213 |  | PASS | test_data/TD-TC-006213.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL | business_scenario | request | TC-006214 |  | PASS | test_data/TD-TC-006214.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL | business_scenario | request | TC-006215 |  | PASS | test_data/TD-TC-006215.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL | business_scenario | request | TC-006217 |  | PASS | test_data/TD-TC-006217.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL | business_scenario | request | TC-006218 |  | PASS | test_data/TD-TC-006218.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL | business_scenario | request | TC-006224 |  | PASS | test_data/TD-TC-006224.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL | business_scenario | request | TC-006225 |  | PASS | test_data/TD-TC-006225.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL | business_scenario | request | TC-006226 |  | PASS | test_data/TD-TC-006226.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL | business_scenario | request | TC-006227 |  | PASS | test_data/TD-TC-006227.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL | business_scenario | request | TC-006230 |  | PASS | test_data/TD-TC-006230.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL | business_scenario | request | TC-006231 |  | PASS | step 1: test_data/TD-TC-006231.step1.purchase.json; step 2: test_data/TD-TC-006231.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL | business_scenario | request | TC-006232 |  | PASS | step 1: test_data/TD-TC-006232.step1.purchase.json; step 2: test_data/TD-TC-006232.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL | business_scenario | request | TC-006233 |  | PASS | step 1: test_data/TD-TC-006233.step1.purchase.json; step 2: test_data/TD-TC-006233.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL | business_scenario | request | TC-006234 |  | PASS | step 1: test_data/TD-TC-006234.step1.purchase.json; step 2: test_data/TD-TC-006234.step2.reversal.json; step 3: test_data/TD-TC-006234.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL | business_scenario | request | TC-006235 |  | PASS | step 1: test_data/TD-TC-006235.step1.purchase.json; step 2: test_data/TD-TC-006235.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL | business_scenario | request | TC-006238 |  | PASS | test_data/TD-TC-006238.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL | business_scenario | request | TC-006239 |  | PASS | test_data/TD-TC-006239.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL | business_scenario | request | TC-006241 |  | PASS | test_data/TD-TC-006241.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006321 |  | PASS | test_data/TD-TC-006321.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006322 |  | PASS | step 1: test_data/TD-TC-006322.step1.return.json; step 2: test_data/TD-TC-006322.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006323 |  | PASS | step 1: test_data/TD-TC-006323.step1.return.json; step 2: test_data/TD-TC-006323.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006324 |  | PASS | step 1: test_data/TD-TC-006324.step1.return.json; step 2: test_data/TD-TC-006324.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-006325 |  | PASS | test_data/TD-TC-006325.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-006331 |  | PASS | test_data/TD-TC-006331.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-006332 |  | PASS | step 1: test_data/TD-TC-006332.step1.return.json; step 2: test_data/TD-TC-006332.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-006333 |  | PASS | step 1: test_data/TD-TC-006333.step1.return.json; step 2: test_data/TD-TC-006333.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-006334 |  | PASS | step 1: test_data/TD-TC-006334.step1.return.json; step 2: test_data/TD-TC-006334.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-006335 |  | PASS | test_data/TD-TC-006335.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-MAGSTRIPE | business_scenario | request | TC-006315 |  | PASS | test_data/TD-TC-006315.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-MAGSTRIPE | business_scenario | request | TC-006316 |  | PASS | step 1: test_data/TD-TC-006316.step1.return.json; step 2: test_data/TD-TC-006316.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-MAGSTRIPE | business_scenario | request | TC-006317 |  | PASS | step 1: test_data/TD-TC-006317.step1.return.json; step 2: test_data/TD-TC-006317.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-MAGSTRIPE | business_scenario | request | TC-006318 |  | PASS | step 1: test_data/TD-TC-006318.step1.return.json; step 2: test_data/TD-TC-006318.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-MAGSTRIPE | business_scenario | request | TC-006320 |  | PASS | step 1: test_data/TD-TC-006320.step1.return.json; step 2: test_data/TD-TC-006320.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-MAGSTRIPE | business_scenario | request | TC-006337 |  | PASS | test_data/TD-TC-006337.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-MAGSTRIPE | business_scenario | request | TC-006340 |  | PASS | test_data/TD-TC-006340.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-MANUAL | business_scenario | request | TC-006326 |  | PASS | test_data/TD-TC-006326.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-MANUAL | business_scenario | request | TC-006327 |  | PASS | step 1: test_data/TD-TC-006327.step1.return.json; step 2: test_data/TD-TC-006327.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-MANUAL | business_scenario | request | TC-006328 |  | PASS | step 1: test_data/TD-TC-006328.step1.return.json; step 2: test_data/TD-TC-006328.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-MANUAL | business_scenario | request | TC-006329 |  | PASS | step 1: test_data/TD-TC-006329.step1.return.json; step 2: test_data/TD-TC-006329.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-MANUAL | business_scenario | request | TC-006330 |  | PASS | test_data/TD-TC-006330.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-F24491F7 | BUYPASS ATL105 BUYPASS Fleet | TS-ATL105-FLEET-BUYPASS-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-F24491F7 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 BUYPASS Fleet
Segment `UNMAPPED` · Source page 521 · Derivation `business_requirement`

- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006284** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Magnetic Stripe — TC-006284 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006284.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006285** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Magnetic Stripe — TC-006285 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006285.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006286** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Magnetic Stripe — TC-006286 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006286.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006286.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006286.step2.completion.json`
  - **TC-006287** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Magnetic Stripe — TC-006287 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006287.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006287.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006287.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-006287.step3.reversal.json`
  - **TC-006288** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Magnetic Stripe — TC-006288 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006288.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006288.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006288.step2.completion.json`
  - **TC-006289** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Magnetic Stripe — TC-006289 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006289.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006289.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006289.step2.completion.json`
  - **TC-006290** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Magnetic Stripe — TC-006290 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006290.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006290.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006290.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006290.step3.totals.json`
  - **TC-006291** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Magnetic Stripe — TC-006291 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006291.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006291.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006291.step2.totals.json`
  - **TC-006292** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Magnetic Stripe — TC-006292 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006292.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006292.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006292.step2.completion.json`
  - **TC-006293** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Magnetic Stripe — TC-006293 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006293.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006336** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Magnetic Stripe — TC-006336 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006336.json` — 5 segments, 42 elements (20 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006305** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Mobile Commerce Device — TC-006305 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006305.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006306** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Mobile Commerce Device — TC-006306 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006306.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006307** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Mobile Commerce Device — TC-006307 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006307.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006307.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006307.step2.completion.json`
  - **TC-006308** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Mobile Commerce Device — TC-006308 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006308.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006308.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006308.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-006308.step3.reversal.json`
  - **TC-006309** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Mobile Commerce Device — TC-006309 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006309.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006309.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006309.step2.completion.json`
  - **TC-006310** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Mobile Commerce Device — TC-006310 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006310.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006310.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006310.step2.completion.json`
  - **TC-006311** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Mobile Commerce Device — TC-006311 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006311.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006311.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006311.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006311.step3.totals.json`
  - **TC-006312** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Mobile Commerce Device — TC-006312 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006312.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006312.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006312.step2.totals.json`
  - **TC-006313** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Mobile Commerce Device — TC-006313 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006313.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006313.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006313.step2.completion.json`
  - **TC-006314** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Mobile Commerce Device — TC-006314 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006314.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006273** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Magnetic Stripe — TC-006273 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006273.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006274** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Magnetic Stripe — TC-006274 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006274.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006275** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Magnetic Stripe — TC-006275 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006275.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006275.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006275.step2.completion.json`
  - **TC-006276** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Magnetic Stripe — TC-006276 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006276.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006276.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006276.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-006276.step3.reversal.json`
  - **TC-006277** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Magnetic Stripe — TC-006277 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006277.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006277.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006277.step2.completion.json`
  - **TC-006278** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Magnetic Stripe — TC-006278 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006278.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006278.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006278.step2.completion.json`
  - **TC-006279** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Magnetic Stripe — TC-006279 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006279.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006279.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006279.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006279.step3.totals.json`
  - **TC-006280** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Magnetic Stripe — TC-006280 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006280.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006280.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006280.step2.totals.json`
  - **TC-006282** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Magnetic Stripe — TC-006282 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006282.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006282.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006282.step2.completion.json`
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006339** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Magnetic Stripe — TC-006339 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006339.json` — 5 segments, 42 elements (19 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MANUAL** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006294** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Manual / Keyed — TC-006294 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006294.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006295** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Manual / Keyed — TC-006295 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006295.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006296** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Manual / Keyed — TC-006296 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006296.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006296.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006296.step2.completion.json`
  - **TC-006297** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Manual / Keyed — TC-006297 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006297.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006297.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006297.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-006297.step3.reversal.json`
  - **TC-006298** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Manual / Keyed — TC-006298 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006298.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006298.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006298.step2.completion.json`
  - **TC-006299** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Manual / Keyed — TC-006299 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006299.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006299.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006299.step2.completion.json`
  - **TC-006300** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Manual / Keyed — TC-006300 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006300.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006300.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006300.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006300.step3.totals.json`
  - **TC-006301** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Manual / Keyed — TC-006301 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006301.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006301.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006301.step2.totals.json`
  - **TC-006303** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Manual / Keyed — TC-006303 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006303.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-006303.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-006303.step2.completion.json`
  - **TC-006304** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Manual / Keyed — TC-006304 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006304.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006338** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Manual / Keyed — TC-006338 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006338.json` — 5 segments, 42 elements (20 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3001` (spec_derived, pNone); `100.SegmentLength = 081` (spec_derived, pNone)
- **TS-ATL105-FLEET-BUYPASS-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006180** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006180 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006180.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006182** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006182 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006182.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006183** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006183 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006183.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006184** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006184 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006184.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006185** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006185 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006185.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006187** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006187 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006187.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006188** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006188 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006188.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006193** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006193 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006193.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006194** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006194 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006194.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006195** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006195 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006195.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006196** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006196 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006196.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006199** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006199 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006199.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006199.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006199.step2.reversal.json`
  - **TC-006200** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006200 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006200.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006200.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-006200.step2.void.json`
  - **TC-006201** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006201 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006201.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006201.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-006201.step2.split-tender.json`
  - **TC-006202** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006202 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006202.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006202.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006202.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006202.step3.totals.json`
  - **TC-006203** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006203 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006203.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006203.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006203.step2.totals.json`
  - **TC-006206** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006206 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006206.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006207** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006207 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006207.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006209** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-006209 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006209.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006242** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006242 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006242.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006244** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006244 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006244.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006245** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006245 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006245.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006246** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006246 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006246.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006247** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006247 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006247.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006249** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006249 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006249.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006250** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006250 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006250.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006255** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006255 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006255.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006256** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006256 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006256.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006257** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006257 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006257.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006258** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006258 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006258.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006261** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006261 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006261.json` — 6 segments, 51 elements (24 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006262** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006262 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006262.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006262.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006262.step2.reversal.json`
  - **TC-006263** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006263 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006263.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006263.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-006263.step2.void.json`
  - **TC-006264** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006264 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006264.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006264.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-006264.step2.split-tender.json`
  - **TC-006265** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006265 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006265.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006265.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006265.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006265.step3.totals.json`
  - **TC-006266** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006266 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006266.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006266.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006266.step2.totals.json`
  - **TC-006269** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006269 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006269.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006270** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006270 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006270.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006272** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-006272 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006272.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006140** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006140 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006140.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006142** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006142 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006142.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006143** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006143 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006143.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006144** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006144 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006144.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006145** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006145 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006145.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006147** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006147 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006147.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006148** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006148 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006148.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006154** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006154 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006154.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006155** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006155 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006155.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006156** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006156 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006156.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006157** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006157 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006157.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006158** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006158 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006158.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006161** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006161 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006161.json` — 5 segments, 52 elements (24 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006162** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006162 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006162.json` — 5 segments, 49 elements (21 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006163** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006163 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006163.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006163.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006163.step2.reversal.json`
  - **TC-006164** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006164 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006164.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006164.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-006164.step2.void.json`
  - **TC-006165** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006165 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006165.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006165.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-006165.step2.split-tender.json`
  - **TC-006166** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006166 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006166.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006166.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006166.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006166.step3.totals.json`
  - **TC-006167** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006167 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006167.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006167.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006167.step2.totals.json`
  - **TC-006171** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006171 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006171.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006173** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006173 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006173.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006174** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006174 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006174.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006175** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006175 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006175.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006176** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006176 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006176.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Z001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006177** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006177 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006177.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006178** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006178 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006178.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006179** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe — TC-006179 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006179.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006210** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed — TC-006210 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006210.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006212** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed — TC-006212 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006212.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006213** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed — TC-006213 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006213.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006214** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed — TC-006214 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006214.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006215** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed — TC-006215 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006215.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006217** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed — TC-006217 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006217.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006218** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed — TC-006218 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006218.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006224** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed — TC-006224 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006224.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006225** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed — TC-006225 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006225.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006226** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed — TC-006226 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006226.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006227** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed — TC-006227 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006227.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006230** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed — TC-006230 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006230.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006231** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed — TC-006231 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006231.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006231.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006231.step2.reversal.json`
  - **TC-006232** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed — TC-006232 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006232.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006232.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-006232.step2.void.json`
  - **TC-006233** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed — TC-006233 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006233.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006233.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-006233.step2.split-tender.json`
  - **TC-006234** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed — TC-006234 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006234.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006234.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006234.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-006234.step3.totals.json`
  - **TC-006235** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed — TC-006235 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006235.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-006235.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006235.step2.totals.json`
  - **TC-006238** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed — TC-006238 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006238.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006239** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed — TC-006239 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006239.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006241** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed — TC-006241 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006241.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006321** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Contactless Magnetic Stripe — TC-006321 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006321.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006322** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Contactless Magnetic Stripe — TC-006322 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006322.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006322.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006322.step2.reversal.json`
  - **TC-006323** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Contactless Magnetic Stripe — TC-006323 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006323.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006323.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006323.step2.reversal.json`
  - **TC-006324** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Contactless Magnetic Stripe — TC-006324 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006324.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006324.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006324.step2.totals.json`
  - **TC-006325** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Contactless Magnetic Stripe — TC-006325 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006325.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006331** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-006331 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006331.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006332** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-006332 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006332.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006332.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006332.step2.reversal.json`
  - **TC-006333** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-006333 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006333.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006333.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006333.step2.reversal.json`
  - **TC-006334** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-006334 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006334.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006334.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006334.step2.totals.json`
  - **TC-006335** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-006335 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006335.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-RETURN-MAGSTRIPE** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006315** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Magnetic Stripe — TC-006315 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006315.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-006316** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Magnetic Stripe — TC-006316 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006316.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006316.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006316.step2.reversal.json`
  - **TC-006317** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Magnetic Stripe — TC-006317 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006317.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006317.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006317.step2.reversal.json`
  - **TC-006318** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Magnetic Stripe — TC-006318 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006318.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006318.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006318.step2.totals.json`
  - **TC-006320** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Magnetic Stripe — TC-006320 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006320.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006320.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-006320.step2.void-return.json`
  - **TC-006337** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Magnetic Stripe — TC-006337 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006337.json` — 5 segments, 41 elements (19 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-006340** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Magnetic Stripe — TC-006340 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006340.json` — 5 segments, 41 elements (19 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 114` (spec_derived, pNone)
- **TS-ATL105-FLEET-BUYPASS-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-RETURN-MANUAL** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-006326** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Manual / Keyed — TC-006326 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006326.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-006327** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Manual / Keyed — TC-006327 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006327.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006327.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006327.step2.reversal.json`
  - **TC-006328** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Manual / Keyed — TC-006328 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006328.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006328.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-006328.step2.reversal.json`
  - **TC-006329** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Manual / Keyed — TC-006329 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006329.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-006329.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-006329.step2.totals.json`
  - **TC-006330** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Manual / Keyed — TC-006330 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-006330.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7001` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-BUYPASS-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-BUYPASS-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 BUYPASS Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
