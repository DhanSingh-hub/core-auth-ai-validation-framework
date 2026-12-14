# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-bc9cf21615` · Filter `full-atl105` · Selection `{"network": ["WRIGHT_EXPRESS"], "platform": ["BUYPASS"], "program": ["FLEET"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T15:11:41.353021+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T15:11:48.171596+00:00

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
| Total scenarios / test cases | 154 / 260 |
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
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021346 |  | PASS | test_data/TD-TC-021346.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021347 |  | PASS | test_data/TD-TC-021347.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021348 |  | PASS | step 1: test_data/TD-TC-021348.step1.auth-only.json; step 2: test_data/TD-TC-021348.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021349 |  | PASS | step 1: test_data/TD-TC-021349.step1.auth-only.json; step 2: test_data/TD-TC-021349.step2.completion.json; step 3: test_data/TD-TC-021349.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021350 |  | PASS | step 1: test_data/TD-TC-021350.step1.auth-only.json; step 2: test_data/TD-TC-021350.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021351 |  | PASS | step 1: test_data/TD-TC-021351.step1.auth-only.json; step 2: test_data/TD-TC-021351.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021352 |  | PASS | step 1: test_data/TD-TC-021352.step1.auth-only.json; step 2: test_data/TD-TC-021352.step2.completion.json; step 3: test_data/TD-TC-021352.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021353 |  | PASS | step 1: test_data/TD-TC-021353.step1.auth-only.json; step 2: test_data/TD-TC-021353.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021354 |  | PASS | step 1: test_data/TD-TC-021354.step1.auth-only.json; step 2: test_data/TD-TC-021354.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021355 |  | PASS | test_data/TD-TC-021355.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021377 |  | PASS | test_data/TD-TC-021377.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021378 |  | PASS | test_data/TD-TC-021378.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021379 |  | PASS | step 1: test_data/TD-TC-021379.step1.auth-only.json; step 2: test_data/TD-TC-021379.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021380 |  | PASS | step 1: test_data/TD-TC-021380.step1.auth-only.json; step 2: test_data/TD-TC-021380.step2.completion.json; step 3: test_data/TD-TC-021380.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021381 |  | PASS | step 1: test_data/TD-TC-021381.step1.auth-only.json; step 2: test_data/TD-TC-021381.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021382 |  | PASS | step 1: test_data/TD-TC-021382.step1.auth-only.json; step 2: test_data/TD-TC-021382.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021383 |  | PASS | step 1: test_data/TD-TC-021383.step1.auth-only.json; step 2: test_data/TD-TC-021383.step2.completion.json; step 3: test_data/TD-TC-021383.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021384 |  | PASS | step 1: test_data/TD-TC-021384.step1.auth-only.json; step 2: test_data/TD-TC-021384.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021385 |  | PASS | step 1: test_data/TD-TC-021385.step1.auth-only.json; step 2: test_data/TD-TC-021385.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-021386 |  | PASS | test_data/TD-TC-021386.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-021308 |  | PASS | test_data/TD-TC-021308.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-021309 |  | PASS | test_data/TD-TC-021309.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-021310 |  | PASS | step 1: test_data/TD-TC-021310.step1.auth-only.json; step 2: test_data/TD-TC-021310.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-021311 |  | PASS | step 1: test_data/TD-TC-021311.step1.auth-only.json; step 2: test_data/TD-TC-021311.step2.completion.json; step 3: test_data/TD-TC-021311.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-021312 |  | PASS | step 1: test_data/TD-TC-021312.step1.auth-only.json; step 2: test_data/TD-TC-021312.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-021313 |  | PASS | step 1: test_data/TD-TC-021313.step1.auth-only.json; step 2: test_data/TD-TC-021313.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-021314 |  | PASS | step 1: test_data/TD-TC-021314.step1.auth-only.json; step 2: test_data/TD-TC-021314.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-021315 |  | PASS | step 1: test_data/TD-TC-021315.step1.auth-only.json; step 2: test_data/TD-TC-021315.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-021316 |  | PASS | step 1: test_data/TD-TC-021316.step1.auth-only.json; step 2: test_data/TD-TC-021316.step2.completion.json; step 3: test_data/TD-TC-021316.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-021317 |  | PASS | step 1: test_data/TD-TC-021317.step1.auth-only.json; step 2: test_data/TD-TC-021317.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-021318 |  | PASS | test_data/TD-TC-021318.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-021320 |  | PASS | step 1: test_data/TD-TC-021320.step1.auth-only.json; step 2: test_data/TD-TC-021320.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-021322 |  | PASS | test_data/TD-TC-021322.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-021323 |  | PASS | test_data/TD-TC-021323.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-021324 |  | PASS | step 1: test_data/TD-TC-021324.step1.auth-only.json; step 2: test_data/TD-TC-021324.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-021325 |  | PASS | step 1: test_data/TD-TC-021325.step1.auth-only.json; step 2: test_data/TD-TC-021325.step2.completion.json; step 3: test_data/TD-TC-021325.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-021326 |  | PASS | step 1: test_data/TD-TC-021326.step1.auth-only.json; step 2: test_data/TD-TC-021326.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-021327 |  | PASS | step 1: test_data/TD-TC-021327.step1.auth-only.json; step 2: test_data/TD-TC-021327.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-021328 |  | PASS | step 1: test_data/TD-TC-021328.step1.auth-only.json; step 2: test_data/TD-TC-021328.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-021329 |  | PASS | step 1: test_data/TD-TC-021329.step1.auth-only.json; step 2: test_data/TD-TC-021329.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-021330 |  | PASS | step 1: test_data/TD-TC-021330.step1.auth-only.json; step 2: test_data/TD-TC-021330.step2.completion.json; step 3: test_data/TD-TC-021330.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-021331 |  | PASS | step 1: test_data/TD-TC-021331.step1.auth-only.json; step 2: test_data/TD-TC-021331.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-021332 |  | PASS | test_data/TD-TC-021332.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-021333 |  | PASS | step 1: test_data/TD-TC-021333.step1.auth-only.json; step 2: test_data/TD-TC-021333.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-021425 |  | PASS | test_data/TD-TC-021425.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-021367 |  | PASS | test_data/TD-TC-021367.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-021368 |  | PASS | test_data/TD-TC-021368.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-021369 |  | PASS | step 1: test_data/TD-TC-021369.step1.auth-only.json; step 2: test_data/TD-TC-021369.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-021370 |  | PASS | step 1: test_data/TD-TC-021370.step1.auth-only.json; step 2: test_data/TD-TC-021370.step2.completion.json; step 3: test_data/TD-TC-021370.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-021371 |  | PASS | step 1: test_data/TD-TC-021371.step1.auth-only.json; step 2: test_data/TD-TC-021371.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-021372 |  | PASS | step 1: test_data/TD-TC-021372.step1.auth-only.json; step 2: test_data/TD-TC-021372.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-021373 |  | PASS | step 1: test_data/TD-TC-021373.step1.auth-only.json; step 2: test_data/TD-TC-021373.step2.completion.json; step 3: test_data/TD-TC-021373.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-021374 |  | PASS | step 1: test_data/TD-TC-021374.step1.auth-only.json; step 2: test_data/TD-TC-021374.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-021375 |  | PASS | step 1: test_data/TD-TC-021375.step1.auth-only.json; step 2: test_data/TD-TC-021375.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-021376 |  | PASS | test_data/TD-TC-021376.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021335 |  | PASS | test_data/TD-TC-021335.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021336 |  | PASS | test_data/TD-TC-021336.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021337 |  | PASS | step 1: test_data/TD-TC-021337.step1.auth-only.json; step 2: test_data/TD-TC-021337.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021338 |  | PASS | step 1: test_data/TD-TC-021338.step1.auth-only.json; step 2: test_data/TD-TC-021338.step2.completion.json; step 3: test_data/TD-TC-021338.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021339 |  | PASS | step 1: test_data/TD-TC-021339.step1.auth-only.json; step 2: test_data/TD-TC-021339.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021340 |  | PASS | step 1: test_data/TD-TC-021340.step1.auth-only.json; step 2: test_data/TD-TC-021340.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021341 |  | PASS | step 1: test_data/TD-TC-021341.step1.auth-only.json; step 2: test_data/TD-TC-021341.step2.completion.json; step 3: test_data/TD-TC-021341.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021342 |  | PASS | step 1: test_data/TD-TC-021342.step1.auth-only.json; step 2: test_data/TD-TC-021342.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-021344 |  | PASS | step 1: test_data/TD-TC-021344.step1.auth-only.json; step 2: test_data/TD-TC-021344.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-021356 |  | PASS | test_data/TD-TC-021356.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-021357 |  | PASS | test_data/TD-TC-021357.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-021358 |  | PASS | step 1: test_data/TD-TC-021358.step1.auth-only.json; step 2: test_data/TD-TC-021358.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-021359 |  | PASS | step 1: test_data/TD-TC-021359.step1.auth-only.json; step 2: test_data/TD-TC-021359.step2.completion.json; step 3: test_data/TD-TC-021359.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-021360 |  | PASS | step 1: test_data/TD-TC-021360.step1.auth-only.json; step 2: test_data/TD-TC-021360.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-021361 |  | PASS | step 1: test_data/TD-TC-021361.step1.auth-only.json; step 2: test_data/TD-TC-021361.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-021362 |  | PASS | step 1: test_data/TD-TC-021362.step1.auth-only.json; step 2: test_data/TD-TC-021362.step2.completion.json; step 3: test_data/TD-TC-021362.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-021363 |  | PASS | step 1: test_data/TD-TC-021363.step1.auth-only.json; step 2: test_data/TD-TC-021363.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-021365 |  | PASS | step 1: test_data/TD-TC-021365.step1.auth-only.json; step 2: test_data/TD-TC-021365.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MANUAL | business_scenario | request | TC-021366 |  | PASS | test_data/TD-TC-021366.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021185 |  | PASS | test_data/TD-TC-021185.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021187 |  | PASS | test_data/TD-TC-021187.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021188 |  | PASS | test_data/TD-TC-021188.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021189 |  | PASS | test_data/TD-TC-021189.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021190 |  | PASS | test_data/TD-TC-021190.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021192 |  | PASS | test_data/TD-TC-021192.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021193 |  | PASS | test_data/TD-TC-021193.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021198 |  | PASS | test_data/TD-TC-021198.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021199 |  | PASS | test_data/TD-TC-021199.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021200 |  | PASS | test_data/TD-TC-021200.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021201 |  | PASS | test_data/TD-TC-021201.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021204 |  | PASS | step 1: test_data/TD-TC-021204.step1.purchase.json; step 2: test_data/TD-TC-021204.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021205 |  | PASS | step 1: test_data/TD-TC-021205.step1.purchase.json; step 2: test_data/TD-TC-021205.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021206 |  | PASS | step 1: test_data/TD-TC-021206.step1.purchase.json; step 2: test_data/TD-TC-021206.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021207 |  | PASS | step 1: test_data/TD-TC-021207.step1.purchase.json; step 2: test_data/TD-TC-021207.step2.reversal.json; step 3: test_data/TD-TC-021207.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021208 |  | PASS | step 1: test_data/TD-TC-021208.step1.purchase.json; step 2: test_data/TD-TC-021208.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021211 |  | PASS | test_data/TD-TC-021211.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021212 |  | PASS | test_data/TD-TC-021212.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021214 |  | PASS | test_data/TD-TC-021214.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021277 |  | PASS | test_data/TD-TC-021277.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021279 |  | PASS | test_data/TD-TC-021279.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021280 |  | PASS | test_data/TD-TC-021280.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021281 |  | PASS | test_data/TD-TC-021281.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021282 |  | PASS | test_data/TD-TC-021282.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021284 |  | PASS | test_data/TD-TC-021284.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021285 |  | PASS | test_data/TD-TC-021285.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021290 |  | PASS | test_data/TD-TC-021290.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021291 |  | PASS | test_data/TD-TC-021291.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021292 |  | PASS | test_data/TD-TC-021292.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021293 |  | PASS | test_data/TD-TC-021293.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021296 |  | PASS | test_data/TD-TC-021296.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021297 |  | PASS | step 1: test_data/TD-TC-021297.step1.purchase.json; step 2: test_data/TD-TC-021297.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021298 |  | PASS | step 1: test_data/TD-TC-021298.step1.purchase.json; step 2: test_data/TD-TC-021298.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021299 |  | PASS | step 1: test_data/TD-TC-021299.step1.purchase.json; step 2: test_data/TD-TC-021299.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021300 |  | PASS | step 1: test_data/TD-TC-021300.step1.purchase.json; step 2: test_data/TD-TC-021300.step2.reversal.json; step 3: test_data/TD-TC-021300.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021301 |  | PASS | step 1: test_data/TD-TC-021301.step1.purchase.json; step 2: test_data/TD-TC-021301.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021304 |  | PASS | test_data/TD-TC-021304.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021305 |  | PASS | test_data/TD-TC-021305.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-021307 |  | PASS | test_data/TD-TC-021307.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021081 |  | PASS | test_data/TD-TC-021081.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021083 |  | PASS | test_data/TD-TC-021083.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021084 |  | PASS | test_data/TD-TC-021084.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021085 |  | PASS | test_data/TD-TC-021085.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021086 |  | PASS | test_data/TD-TC-021086.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021088 |  | PASS | test_data/TD-TC-021088.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021089 |  | PASS | test_data/TD-TC-021089.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021095 |  | PASS | test_data/TD-TC-021095.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021096 |  | PASS | test_data/TD-TC-021096.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021097 |  | PASS | test_data/TD-TC-021097.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021098 |  | PASS | test_data/TD-TC-021098.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021099 |  | PASS | test_data/TD-TC-021099.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021100 |  | PASS | test_data/TD-TC-021100.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021104 |  | PASS | test_data/TD-TC-021104.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021105 |  | PASS | test_data/TD-TC-021105.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021106 |  | PASS | step 1: test_data/TD-TC-021106.step1.purchase.json; step 2: test_data/TD-TC-021106.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021107 |  | PASS | step 1: test_data/TD-TC-021107.step1.purchase.json; step 2: test_data/TD-TC-021107.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021108 |  | PASS | step 1: test_data/TD-TC-021108.step1.purchase.json; step 2: test_data/TD-TC-021108.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021109 |  | PASS | step 1: test_data/TD-TC-021109.step1.purchase.json; step 2: test_data/TD-TC-021109.step2.reversal.json; step 3: test_data/TD-TC-021109.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021110 |  | PASS | step 1: test_data/TD-TC-021110.step1.purchase.json; step 2: test_data/TD-TC-021110.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021114 |  | PASS | test_data/TD-TC-021114.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021116 |  | PASS | test_data/TD-TC-021116.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021117 |  | PASS | test_data/TD-TC-021117.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021118 |  | PASS | test_data/TD-TC-021118.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021119 |  | PASS | test_data/TD-TC-021119.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021120 |  | PASS | test_data/TD-TC-021120.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021121 |  | PASS | test_data/TD-TC-021121.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021122 |  | PASS | test_data/TD-TC-021122.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT | business_scenario | request | TC-021432 |  | PASS | test_data/TD-TC-021432.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request | TC-021428 |  | PASS | test_data/TD-TC-021428.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request | TC-021434 |  | PASS | test_data/TD-TC-021434.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-021123 |  | PASS | test_data/TD-TC-021123.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-021125 |  | PASS | test_data/TD-TC-021125.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-021126 |  | PASS | test_data/TD-TC-021126.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-021127 |  | PASS | test_data/TD-TC-021127.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-021128 |  | PASS | test_data/TD-TC-021128.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-021130 |  | PASS | test_data/TD-TC-021130.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-021131 |  | PASS | test_data/TD-TC-021131.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-021136 |  | PASS | test_data/TD-TC-021136.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-021137 |  | PASS | test_data/TD-TC-021137.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-021138 |  | PASS | test_data/TD-TC-021138.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-021139 |  | PASS | test_data/TD-TC-021139.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-021143 |  | PASS | step 1: test_data/TD-TC-021143.step1.purchase.json; step 2: test_data/TD-TC-021143.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-021144 |  | PASS | step 1: test_data/TD-TC-021144.step1.purchase.json; step 2: test_data/TD-TC-021144.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-021145 |  | PASS | step 1: test_data/TD-TC-021145.step1.purchase.json; step 2: test_data/TD-TC-021145.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-021146 |  | PASS | step 1: test_data/TD-TC-021146.step1.purchase.json; step 2: test_data/TD-TC-021146.step2.reversal.json; step 3: test_data/TD-TC-021146.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-021147 |  | PASS | step 1: test_data/TD-TC-021147.step1.purchase.json; step 2: test_data/TD-TC-021147.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-021151 |  | PASS | test_data/TD-TC-021151.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-021153 |  | PASS | test_data/TD-TC-021153.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-021431 |  | PASS | test_data/TD-TC-021431.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request | TC-021427 |  | PASS | test_data/TD-TC-021427.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-021247 |  | PASS | test_data/TD-TC-021247.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-021249 |  | PASS | test_data/TD-TC-021249.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-021250 |  | PASS | test_data/TD-TC-021250.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-021251 |  | PASS | test_data/TD-TC-021251.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-021252 |  | PASS | test_data/TD-TC-021252.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-021254 |  | PASS | test_data/TD-TC-021254.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-021255 |  | PASS | test_data/TD-TC-021255.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-021260 |  | PASS | test_data/TD-TC-021260.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-021261 |  | PASS | test_data/TD-TC-021261.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-021262 |  | PASS | test_data/TD-TC-021262.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-021263 |  | PASS | test_data/TD-TC-021263.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-021266 |  | PASS | step 1: test_data/TD-TC-021266.step1.purchase.json; step 2: test_data/TD-TC-021266.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-021267 |  | PASS | step 1: test_data/TD-TC-021267.step1.purchase.json; step 2: test_data/TD-TC-021267.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-021268 |  | PASS | step 1: test_data/TD-TC-021268.step1.purchase.json; step 2: test_data/TD-TC-021268.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-021269 |  | PASS | step 1: test_data/TD-TC-021269.step1.purchase.json; step 2: test_data/TD-TC-021269.step2.reversal.json; step 3: test_data/TD-TC-021269.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-021270 |  | PASS | step 1: test_data/TD-TC-021270.step1.purchase.json; step 2: test_data/TD-TC-021270.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-021273 |  | PASS | test_data/TD-TC-021273.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-021274 |  | PASS | test_data/TD-TC-021274.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-021276 |  | PASS | test_data/TD-TC-021276.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021154 |  | PASS | test_data/TD-TC-021154.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021156 |  | PASS | test_data/TD-TC-021156.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021157 |  | PASS | test_data/TD-TC-021157.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021158 |  | PASS | test_data/TD-TC-021158.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021159 |  | PASS | test_data/TD-TC-021159.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021161 |  | PASS | test_data/TD-TC-021161.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021162 |  | PASS | test_data/TD-TC-021162.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021168 |  | PASS | test_data/TD-TC-021168.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021169 |  | PASS | test_data/TD-TC-021169.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021170 |  | PASS | test_data/TD-TC-021170.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021171 |  | PASS | test_data/TD-TC-021171.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021174 |  | PASS | step 1: test_data/TD-TC-021174.step1.purchase.json; step 2: test_data/TD-TC-021174.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021175 |  | PASS | step 1: test_data/TD-TC-021175.step1.purchase.json; step 2: test_data/TD-TC-021175.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021176 |  | PASS | step 1: test_data/TD-TC-021176.step1.purchase.json; step 2: test_data/TD-TC-021176.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021177 |  | PASS | step 1: test_data/TD-TC-021177.step1.purchase.json; step 2: test_data/TD-TC-021177.step2.reversal.json; step 3: test_data/TD-TC-021177.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021178 |  | PASS | step 1: test_data/TD-TC-021178.step1.purchase.json; step 2: test_data/TD-TC-021178.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021182 |  | PASS | test_data/TD-TC-021182.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE | business_scenario | request | TC-021184 |  | PASS | test_data/TD-TC-021184.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-021215 |  | PASS | test_data/TD-TC-021215.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-021217 |  | PASS | test_data/TD-TC-021217.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-021218 |  | PASS | test_data/TD-TC-021218.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-021219 |  | PASS | test_data/TD-TC-021219.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-021220 |  | PASS | test_data/TD-TC-021220.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-021222 |  | PASS | test_data/TD-TC-021222.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-021223 |  | PASS | test_data/TD-TC-021223.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-021229 |  | PASS | test_data/TD-TC-021229.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-021230 |  | PASS | test_data/TD-TC-021230.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-021231 |  | PASS | test_data/TD-TC-021231.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-021232 |  | PASS | test_data/TD-TC-021232.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-021235 |  | PASS | test_data/TD-TC-021235.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-021236 |  | PASS | step 1: test_data/TD-TC-021236.step1.purchase.json; step 2: test_data/TD-TC-021236.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-021237 |  | PASS | step 1: test_data/TD-TC-021237.step1.purchase.json; step 2: test_data/TD-TC-021237.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-021238 |  | PASS | step 1: test_data/TD-TC-021238.step1.purchase.json; step 2: test_data/TD-TC-021238.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-021239 |  | PASS | step 1: test_data/TD-TC-021239.step1.purchase.json; step 2: test_data/TD-TC-021239.step2.reversal.json; step 3: test_data/TD-TC-021239.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-021240 |  | PASS | step 1: test_data/TD-TC-021240.step1.purchase.json; step 2: test_data/TD-TC-021240.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-021243 |  | PASS | test_data/TD-TC-021243.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-021244 |  | PASS | test_data/TD-TC-021244.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL | business_scenario | request | TC-021246 |  | PASS | test_data/TD-TC-021246.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021405 |  | PASS | test_data/TD-TC-021405.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021406 |  | PASS | step 1: test_data/TD-TC-021406.step1.return.json; step 2: test_data/TD-TC-021406.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021407 |  | PASS | step 1: test_data/TD-TC-021407.step1.return.json; step 2: test_data/TD-TC-021407.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021408 |  | PASS | step 1: test_data/TD-TC-021408.step1.return.json; step 2: test_data/TD-TC-021408.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-021409 |  | PASS | test_data/TD-TC-021409.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-021420 |  | PASS | test_data/TD-TC-021420.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-021421 |  | PASS | step 1: test_data/TD-TC-021421.step1.return.json; step 2: test_data/TD-TC-021421.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-021422 |  | PASS | step 1: test_data/TD-TC-021422.step1.return.json; step 2: test_data/TD-TC-021422.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-021423 |  | PASS | step 1: test_data/TD-TC-021423.step1.return.json; step 2: test_data/TD-TC-021423.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-021424 |  | PASS | test_data/TD-TC-021424.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACT | business_scenario | request | TC-021387 |  | PASS | test_data/TD-TC-021387.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACT | business_scenario | request | TC-021388 |  | PASS | step 1: test_data/TD-TC-021388.step1.return.json; step 2: test_data/TD-TC-021388.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACT | business_scenario | request | TC-021389 |  | PASS | step 1: test_data/TD-TC-021389.step1.return.json; step 2: test_data/TD-TC-021389.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACT | business_scenario | request | TC-021390 |  | PASS | step 1: test_data/TD-TC-021390.step1.return.json; step 2: test_data/TD-TC-021390.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACT | business_scenario | request | TC-021391 |  | PASS | test_data/TD-TC-021391.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACT | business_scenario | request | TC-021393 |  | PASS | step 1: test_data/TD-TC-021393.step1.return.json; step 2: test_data/TD-TC-021393.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACT | business_scenario | request | TC-021426 |  | PASS | test_data/TD-TC-021426.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACT | business_scenario | request | TC-021430 |  | PASS | test_data/TD-TC-021430.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACT | business_scenario | request | TC-021433 |  | PASS | test_data/TD-TC-021433.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request | TC-021429 |  | PASS | test_data/TD-TC-021429.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-021394 |  | PASS | test_data/TD-TC-021394.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-021395 |  | PASS | step 1: test_data/TD-TC-021395.step1.return.json; step 2: test_data/TD-TC-021395.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-021396 |  | PASS | step 1: test_data/TD-TC-021396.step1.return.json; step 2: test_data/TD-TC-021396.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-021397 |  | PASS | step 1: test_data/TD-TC-021397.step1.return.json; step 2: test_data/TD-TC-021397.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-021398 |  | PASS | test_data/TD-TC-021398.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_FALLBACK | business_scenario | request | TC-021415 |  | PASS | test_data/TD-TC-021415.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_FALLBACK | business_scenario | request | TC-021416 |  | PASS | step 1: test_data/TD-TC-021416.step1.return.json; step 2: test_data/TD-TC-021416.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_FALLBACK | business_scenario | request | TC-021417 |  | PASS | step 1: test_data/TD-TC-021417.step1.return.json; step 2: test_data/TD-TC-021417.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_FALLBACK | business_scenario | request | TC-021418 |  | PASS | step 1: test_data/TD-TC-021418.step1.return.json; step 2: test_data/TD-TC-021418.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_FALLBACK | business_scenario | request | TC-021419 |  | PASS | test_data/TD-TC-021419.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MAGSTRIPE | business_scenario | request | TC-021400 |  | PASS | test_data/TD-TC-021400.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MAGSTRIPE | business_scenario | request | TC-021401 |  | PASS | step 1: test_data/TD-TC-021401.step1.return.json; step 2: test_data/TD-TC-021401.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MAGSTRIPE | business_scenario | request | TC-021402 |  | PASS | step 1: test_data/TD-TC-021402.step1.return.json; step 2: test_data/TD-TC-021402.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MAGSTRIPE | business_scenario | request | TC-021403 |  | PASS | step 1: test_data/TD-TC-021403.step1.return.json; step 2: test_data/TD-TC-021403.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MANUAL | business_scenario | request | TC-021410 |  | PASS | test_data/TD-TC-021410.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MANUAL | business_scenario | request | TC-021411 |  | PASS | step 1: test_data/TD-TC-021411.step1.return.json; step 2: test_data/TD-TC-021411.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MANUAL | business_scenario | request | TC-021412 |  | PASS | step 1: test_data/TD-TC-021412.step1.return.json; step 2: test_data/TD-TC-021412.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MANUAL | business_scenario | request | TC-021413 |  | PASS | step 1: test_data/TD-TC-021413.step1.return.json; step 2: test_data/TD-TC-021413.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MANUAL | business_scenario | request | TC-021414 |  | PASS | test_data/TD-TC-021414.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-511D2384 | BUYPASS ATL105 Wright Express Fleet | TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-511D2384 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Wright Express Fleet
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021346** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe — TC-021346 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021346.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021347** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe — TC-021347 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021347.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021348** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe — TC-021348 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021348.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021348.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021348.step2.completion.json`
  - **TC-021349** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe — TC-021349 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021349.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021349.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021349.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-021349.step3.reversal.json`
  - **TC-021350** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe — TC-021350 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021350.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021350.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021350.step2.completion.json`
  - **TC-021351** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe — TC-021351 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021351.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021351.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021351.step2.completion.json`
  - **TC-021352** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe — TC-021352 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021352.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021352.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021352.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021352.step3.totals.json`
  - **TC-021353** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe — TC-021353 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021353.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021353.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021353.step2.totals.json`
  - **TC-021354** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe — TC-021354 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021354.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021354.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021354.step2.completion.json`
  - **TC-021355** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe — TC-021355 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021355.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021377** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device — TC-021377 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021377.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021378** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device — TC-021378 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021378.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021379** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device — TC-021379 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021379.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021379.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021379.step2.completion.json`
  - **TC-021380** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device — TC-021380 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021380.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021380.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021380.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-021380.step3.reversal.json`
  - **TC-021381** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device — TC-021381 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021381.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021381.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021381.step2.completion.json`
  - **TC-021382** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device — TC-021382 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021382.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021382.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021382.step2.completion.json`
  - **TC-021383** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device — TC-021383 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021383.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021383.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021383.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021383.step3.totals.json`
  - **TC-021384** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device — TC-021384 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021384.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021384.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021384.step2.totals.json`
  - **TC-021385** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device — TC-021385 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021385.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021385.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021385.step2.completion.json`
  - **TC-021386** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device — TC-021386 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021386.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021308** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip — TC-021308 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021308.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021309** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip — TC-021309 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021309.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021310** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip — TC-021310 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021310.step1.auth-only.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021310.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021310.step2.completion.json`
  - **TC-021311** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip — TC-021311 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021311.step1.auth-only.json` — 6 segments, 159 elements (68 provisional, 43 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021311.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021311.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-021311.step3.reversal.json`
  - **TC-021312** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip — TC-021312 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021312.step1.auth-only.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021312.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021312.step2.completion.json`
  - **TC-021313** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip — TC-021313 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021313.step1.auth-only.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021313.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021313.step2.completion.json`
  - **TC-021314** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip — TC-021314 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021314.step1.auth-only.json` — 6 segments, 113 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021314.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021314.step2.completion.json`
  - **TC-021315** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip — TC-021315 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021315.step1.auth-only.json` — 6 segments, 113 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021315.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021315.step2.completion.json`
  - **TC-021316** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip — TC-021316 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021316.step1.auth-only.json` — 7 segments, 127 elements (56 provisional, 32 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021316.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021316.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021316.step3.totals.json`
  - **TC-021317** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip — TC-021317 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021317.step1.auth-only.json` — 7 segments, 78 elements (31 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021317.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021317.step2.totals.json`
  - **TC-021318** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip — TC-021318 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021318.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021320** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip — TC-021320 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021320.step1.auth-only.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021320.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021320.step2.completion.json`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021322** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip — TC-021322 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021322.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021323** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip — TC-021323 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021323.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021324** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip — TC-021324 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021324.step1.auth-only.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021324.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021324.step2.completion.json`
  - **TC-021325** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip — TC-021325 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021325.step1.auth-only.json` — 6 segments, 159 elements (68 provisional, 43 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021325.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021325.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-021325.step3.reversal.json`
  - **TC-021326** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip — TC-021326 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021326.step1.auth-only.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021326.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021326.step2.completion.json`
  - **TC-021327** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip — TC-021327 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021327.step1.auth-only.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021327.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021327.step2.completion.json`
  - **TC-021328** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip — TC-021328 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021328.step1.auth-only.json` — 6 segments, 113 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021328.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021328.step2.completion.json`
  - **TC-021329** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip — TC-021329 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021329.step1.auth-only.json` — 6 segments, 113 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021329.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021329.step2.completion.json`
  - **TC-021330** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip — TC-021330 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021330.step1.auth-only.json` — 7 segments, 127 elements (56 provisional, 32 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021330.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021330.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021330.step3.totals.json`
  - **TC-021331** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip — TC-021331 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021331.step1.auth-only.json` — 7 segments, 78 elements (31 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021331.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021331.step2.totals.json`
  - **TC-021332** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip — TC-021332 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021332.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021333** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip — TC-021333 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021333.step1.auth-only.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021333.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021333.step2.completion.json`
  - **TC-021425** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip — TC-021425 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021425.json` — 6 segments, 54 elements (25 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3059` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021367** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback — TC-021367 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021367.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021368** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback — TC-021368 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021368.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021369** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback — TC-021369 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021369.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021369.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021369.step2.completion.json`
  - **TC-021370** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback — TC-021370 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021370.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021370.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021370.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-021370.step3.reversal.json`
  - **TC-021371** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback — TC-021371 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021371.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021371.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021371.step2.completion.json`
  - **TC-021372** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback — TC-021372 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021372.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021372.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021372.step2.completion.json`
  - **TC-021373** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback — TC-021373 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021373.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021373.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021373.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021373.step3.totals.json`
  - **TC-021374** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback — TC-021374 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021374.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021374.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021374.step2.totals.json`
  - **TC-021375** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback — TC-021375 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021375.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021375.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021375.step2.completion.json`
  - **TC-021376** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback — TC-021376 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021376.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021335** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe — TC-021335 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021335.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021336** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe — TC-021336 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021336.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021337** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe — TC-021337 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021337.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021337.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021337.step2.completion.json`
  - **TC-021338** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe — TC-021338 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021338.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021338.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021338.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-021338.step3.reversal.json`
  - **TC-021339** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe — TC-021339 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021339.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021339.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021339.step2.completion.json`
  - **TC-021340** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe — TC-021340 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021340.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021340.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021340.step2.completion.json`
  - **TC-021341** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe — TC-021341 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021341.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021341.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021341.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021341.step3.totals.json`
  - **TC-021342** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe — TC-021342 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021342.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021342.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021342.step2.totals.json`
  - **TC-021344** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe — TC-021344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021344.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021344.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021344.step2.completion.json`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MANUAL** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021356** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed — TC-021356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021356.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021357** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed — TC-021357 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021357.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021358** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed — TC-021358 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021358.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021358.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021358.step2.completion.json`
  - **TC-021359** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed — TC-021359 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021359.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021359.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021359.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-021359.step3.reversal.json`
  - **TC-021360** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed — TC-021360 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021360.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021360.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021360.step2.completion.json`
  - **TC-021361** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed — TC-021361 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021361.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021361.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021361.step2.completion.json`
  - **TC-021362** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed — TC-021362 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021362.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021362.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021362.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021362.step3.totals.json`
  - **TC-021363** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed — TC-021363 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021363.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021363.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021363.step2.totals.json`
  - **TC-021365** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed — TC-021365 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021365.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-021365.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-021365.step2.completion.json`
  - **TC-021366** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed — TC-021366 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021366.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021185** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021185 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021185.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021187** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021187 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021187.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021188** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021188 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021188.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021189** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021189 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021189.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021190** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021190 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021190.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021192** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021192 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021192.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021193** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021193 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021193.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021198** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021198 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021198.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021199** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021199 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021199.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021200** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021200 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021200.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021201** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021201 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021201.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021204** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021204 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021204.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021204.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021204.step2.reversal.json`
  - **TC-021205** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021205 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021205.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021205.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-021205.step2.void.json`
  - **TC-021206** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021206 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021206.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021206.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-021206.step2.split-tender.json`
  - **TC-021207** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021207 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021207.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021207.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021207.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021207.step3.totals.json`
  - **TC-021208** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021208 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021208.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021208.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021208.step2.totals.json`
  - **TC-021211** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021211 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021211.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021212** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021212 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021212.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021214** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-021214 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021214.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021277** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021277 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021277.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021279** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021279 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021279.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021280** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021280 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021280.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021281** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021281 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021281.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021282** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021282 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021282.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021284** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021284 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021284.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021285** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021285 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021285.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021290** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021290 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021290.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021291** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021291 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021291.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021292** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021292 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021292.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021293** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021293 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021293.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021296** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021296 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021296.json` — 6 segments, 51 elements (24 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021297** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021297 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021297.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021297.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021297.step2.reversal.json`
  - **TC-021298** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021298 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021298.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021298.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-021298.step2.void.json`
  - **TC-021299** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021299 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021299.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021299.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-021299.step2.split-tender.json`
  - **TC-021300** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021300 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021300.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021300.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021300.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021300.step3.totals.json`
  - **TC-021301** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021301 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021301.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021301.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021301.step2.totals.json`
  - **TC-021304** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021304 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021304.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021305** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021305 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021305.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021307** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-021307 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021307.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021081** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021081 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021081.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021083** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021083 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021083.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021084** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021084 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021084.json` — 6 segments, 64 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021085** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021085 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021085.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021086** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021086 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021086.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021088** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021088 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021088.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021089** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021089 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021089.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021095** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021095 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021095.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021096** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021096 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021096.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021097** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021097 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021097.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021098** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021098 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021098.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021099** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021099 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021099.json` — 6 segments, 64 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021100** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021100 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021100.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021104** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021104 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021104.json` — 6 segments, 64 elements (29 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021105** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021105 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021105.json` — 6 segments, 61 elements (26 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021106** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021106 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021106.step1.purchase.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021106.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021106.step2.reversal.json`
  - **TC-021107** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021107 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021107.step1.purchase.json` — 6 segments, 110 elements (51 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021107.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-021107.step2.void.json`
  - **TC-021108** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021108 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021108.step1.purchase.json` — 6 segments, 121 elements (55 provisional, 30 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021108.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-021108.step2.split-tender.json`
  - **TC-021109** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021109 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021109.step1.purchase.json` — 7 segments, 124 elements (52 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021109.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021109.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021109.step3.totals.json`
  - **TC-021110** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021110 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021110.step1.purchase.json` — 7 segments, 78 elements (31 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021110.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021110.step2.totals.json`
  - **TC-021114** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021114 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021114.json` — 6 segments, 64 elements (29 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021116** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021116 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021116.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021117** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021117 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021117.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021118** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021118 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021118.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021119** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021119 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021119.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Z059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021120** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021120 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021120.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021121** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021121 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021121.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021122** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021122 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021122.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021432** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021432 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021432.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021428** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021428 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021428.json` — 6 segments, 54 elements (24 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
  - **TC-021434** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip — TC-021434 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021434.json` — 7 segments, 57 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021123** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip — TC-021123 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021123.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021125** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip — TC-021125 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021125.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021126** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip — TC-021126 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021126.json` — 6 segments, 64 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021127** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip — TC-021127 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021127.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021128** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip — TC-021128 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021128.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021130** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip — TC-021130 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021130.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021131** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip — TC-021131 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021131.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021136** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip — TC-021136 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021136.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021137** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip — TC-021137 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021137.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021138** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip — TC-021138 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021138.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021139** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip — TC-021139 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021139.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021143** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip — TC-021143 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021143.step1.purchase.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021143.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021143.step2.reversal.json`
  - **TC-021144** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip — TC-021144 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021144.step1.purchase.json` — 6 segments, 110 elements (51 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021144.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-021144.step2.void.json`
  - **TC-021145** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip — TC-021145 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021145.step1.purchase.json` — 6 segments, 121 elements (55 provisional, 30 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021145.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-021145.step2.split-tender.json`
  - **TC-021146** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip — TC-021146 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021146.step1.purchase.json` — 7 segments, 124 elements (52 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021146.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021146.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021146.step3.totals.json`
  - **TC-021147** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip — TC-021147 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021147.step1.purchase.json` — 7 segments, 78 elements (31 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021147.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021147.step2.totals.json`
  - **TC-021151** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip — TC-021151 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021151.json` — 6 segments, 64 elements (29 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021153** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip — TC-021153 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021153.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021431** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip — TC-021431 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021431.json` — 6 segments, 54 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 137` (spec_derived, pNone)
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021427** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip — TC-021427 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021427.json` — 6 segments, 54 elements (24 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021247** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback — TC-021247 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021247.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021249** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback — TC-021249 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021249.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021250** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback — TC-021250 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021250.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021251** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback — TC-021251 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021251.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021252** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback — TC-021252 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021252.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021254** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback — TC-021254 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021254.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021255** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback — TC-021255 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021255.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021260** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback — TC-021260 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021260.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021261** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback — TC-021261 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021261.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021262** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback — TC-021262 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021262.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021263** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback — TC-021263 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021263.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021266** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback — TC-021266 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021266.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021266.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021266.step2.reversal.json`
  - **TC-021267** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback — TC-021267 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021267.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021267.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-021267.step2.void.json`
  - **TC-021268** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback — TC-021268 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021268.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021268.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-021268.step2.split-tender.json`
  - **TC-021269** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback — TC-021269 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021269.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021269.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021269.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021269.step3.totals.json`
  - **TC-021270** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback — TC-021270 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021270.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021270.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021270.step2.totals.json`
  - **TC-021273** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback — TC-021273 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021273.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021274** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback — TC-021274 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021274.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021276** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback — TC-021276 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021276.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021154** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe — TC-021154 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021154.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021156** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe — TC-021156 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021156.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021157** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe — TC-021157 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021157.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021158** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe — TC-021158 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021158.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021159** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe — TC-021159 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021159.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021161** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe — TC-021161 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021161.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021162** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe — TC-021162 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021162.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021168** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe — TC-021168 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021168.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021169** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe — TC-021169 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021169.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021170** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe — TC-021170 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021170.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021171** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe — TC-021171 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021171.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021174** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe — TC-021174 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021174.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021174.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021174.step2.reversal.json`
  - **TC-021175** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe — TC-021175 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021175.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021175.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-021175.step2.void.json`
  - **TC-021176** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe — TC-021176 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021176.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021176.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-021176.step2.split-tender.json`
  - **TC-021177** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe — TC-021177 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021177.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021177.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021177.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021177.step3.totals.json`
  - **TC-021178** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe — TC-021178 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021178.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021178.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021178.step2.totals.json`
  - **TC-021182** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe — TC-021182 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021182.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021184** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe — TC-021184 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021184.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021215** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed — TC-021215 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021215.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021217** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed — TC-021217 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021217.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021218** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed — TC-021218 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021218.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021219** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed — TC-021219 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021219.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021220** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed — TC-021220 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021220.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021222** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed — TC-021222 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021222.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021223** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed — TC-021223 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021223.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021229** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed — TC-021229 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021229.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021230** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed — TC-021230 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021230.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021231** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed — TC-021231 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021231.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021232** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed — TC-021232 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021232.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021235** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed — TC-021235 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021235.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021236** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed — TC-021236 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021236.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021236.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021236.step2.reversal.json`
  - **TC-021237** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed — TC-021237 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021237.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021237.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-021237.step2.void.json`
  - **TC-021238** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed — TC-021238 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021238.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021238.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-021238.step2.split-tender.json`
  - **TC-021239** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed — TC-021239 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021239.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021239.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021239.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-021239.step3.totals.json`
  - **TC-021240** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed — TC-021240 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021240.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-021240.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021240.step2.totals.json`
  - **TC-021243** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed — TC-021243 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021243.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021244** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed — TC-021244 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021244.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021246** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed — TC-021246 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021246.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021405** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe — TC-021405 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021405.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021406** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe — TC-021406 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021406.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021406.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021406.step2.reversal.json`
  - **TC-021407** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe — TC-021407 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021407.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021407.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021407.step2.reversal.json`
  - **TC-021408** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe — TC-021408 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021408.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021408.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021408.step2.totals.json`
  - **TC-021409** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe — TC-021409 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021409.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021420** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-021420 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021420.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021421** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-021421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021421.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021421.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021421.step2.reversal.json`
  - **TC-021422** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-021422 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021422.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021422.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021422.step2.reversal.json`
  - **TC-021423** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-021423 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021423.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021423.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021423.step2.totals.json`
  - **TC-021424** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-021424 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021424.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACT** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021387** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip — TC-021387 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021387.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021388** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip — TC-021388 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021388.step1.return.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021388.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021388.step2.reversal.json`
  - **TC-021389** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip — TC-021389 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021389.step1.return.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021389.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021389.step2.reversal.json`
  - **TC-021390** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip — TC-021390 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021390.step1.return.json` — 7 segments, 78 elements (35 provisional, 18 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021390.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021390.step2.totals.json`
  - **TC-021391** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip — TC-021391 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021391.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021393** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip — TC-021393 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021393.step1.return.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021393.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-021393.step2.void-return.json`
  - **TC-021426** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip — TC-021426 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021426.json` — 6 segments, 53 elements (24 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7059` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-021430** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip — TC-021430 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021430.json` — 6 segments, 54 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7059` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
  - **TC-021433** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip — TC-021433 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021433.json` — 6 segments, 55 elements (25 provisional, 14 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAA#` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7059` (spec_derived, pNone)
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021429** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip — TC-021429 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021429.json` — 7 segments, 55 elements (25 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7059` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021394** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip — TC-021394 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021394.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021395** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip — TC-021395 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021395.step1.return.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021395.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021395.step2.reversal.json`
  - **TC-021396** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip — TC-021396 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021396.step1.return.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021396.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021396.step2.reversal.json`
  - **TC-021397** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip — TC-021397 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021397.step1.return.json` — 7 segments, 78 elements (35 provisional, 18 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021397.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021397.step2.totals.json`
  - **TC-021398** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip — TC-021398 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021398.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_FALLBACK** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021415** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback — TC-021415 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021415.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021416** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback — TC-021416 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021416.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021416.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021416.step2.reversal.json`
  - **TC-021417** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback — TC-021417 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021417.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021417.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021417.step2.reversal.json`
  - **TC-021418** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback — TC-021418 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021418.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021418.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021418.step2.totals.json`
  - **TC-021419** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback — TC-021419 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021419.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MAGSTRIPE** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021400** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe — TC-021400 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021400.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7059` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-021401** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe — TC-021401 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021401.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021401.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021401.step2.reversal.json`
  - **TC-021402** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe — TC-021402 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021402.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021402.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021402.step2.reversal.json`
  - **TC-021403** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe — TC-021403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021403.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021403.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021403.step2.totals.json`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MANUAL** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-021410** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed — TC-021410 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021410.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-021411** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed — TC-021411 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021411.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021411.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021411.step2.reversal.json`
  - **TC-021412** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed — TC-021412 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021412.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021412.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-021412.step2.reversal.json`
  - **TC-021413** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed — TC-021413 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021413.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-021413.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-021413.step2.totals.json`
  - **TC-021414** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed — TC-021414 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-021414.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7059` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-WRIGHT_EXPRESS-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
