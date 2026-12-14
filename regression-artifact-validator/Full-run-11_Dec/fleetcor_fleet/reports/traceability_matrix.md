# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-fdd653037d` · Filter `full-atl105` · Selection `{"network": ["FLEETCOR"], "platform": ["BUYPASS"], "program": ["FLEET"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:41:38.366056+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:41:44.616764+00:00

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
| Total scenarios / test cases | 88 / 189 |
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
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008353 |  | PASS | test_data/TD-TC-008353.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008354 |  | PASS | test_data/TD-TC-008354.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008355 |  | PASS | test_data/TD-TC-008355.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008356 |  | PASS | step 1: test_data/TD-TC-008356.step1.auth-only.json; step 2: test_data/TD-TC-008356.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008357 |  | PASS | step 1: test_data/TD-TC-008357.step1.auth-only.json; step 2: test_data/TD-TC-008357.step2.completion.json; step 3: test_data/TD-TC-008357.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008358 |  | PASS | step 1: test_data/TD-TC-008358.step1.auth-only.json; step 2: test_data/TD-TC-008358.step2.completion.json; step 3: test_data/TD-TC-008358.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008359 |  | PASS | step 1: test_data/TD-TC-008359.step1.auth-only.json; step 2: test_data/TD-TC-008359.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008360 |  | PASS | step 1: test_data/TD-TC-008360.step1.auth-only.json; step 2: test_data/TD-TC-008360.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008361 |  | PASS | step 1: test_data/TD-TC-008361.step1.auth-only.json; step 2: test_data/TD-TC-008361.step2.completion.json; step 3: test_data/TD-TC-008361.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008362 |  | PASS | step 1: test_data/TD-TC-008362.step1.auth-only.json; step 2: test_data/TD-TC-008362.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008363 |  | PASS | step 1: test_data/TD-TC-008363.step1.auth-only.json; step 2: test_data/TD-TC-008363.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008364 |  | PASS | test_data/TD-TC-008364.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008415 |  | PASS | test_data/TD-TC-008415.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008378 |  | PASS | test_data/TD-TC-008378.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008379 |  | PASS | test_data/TD-TC-008379.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008380 |  | PASS | test_data/TD-TC-008380.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008381 |  | PASS | step 1: test_data/TD-TC-008381.step1.auth-only.json; step 2: test_data/TD-TC-008381.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008382 |  | PASS | step 1: test_data/TD-TC-008382.step1.auth-only.json; step 2: test_data/TD-TC-008382.step2.completion.json; step 3: test_data/TD-TC-008382.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008383 |  | PASS | step 1: test_data/TD-TC-008383.step1.auth-only.json; step 2: test_data/TD-TC-008383.step2.completion.json; step 3: test_data/TD-TC-008383.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008384 |  | PASS | step 1: test_data/TD-TC-008384.step1.auth-only.json; step 2: test_data/TD-TC-008384.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008385 |  | PASS | step 1: test_data/TD-TC-008385.step1.auth-only.json; step 2: test_data/TD-TC-008385.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008386 |  | PASS | step 1: test_data/TD-TC-008386.step1.auth-only.json; step 2: test_data/TD-TC-008386.step2.completion.json; step 3: test_data/TD-TC-008386.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008387 |  | PASS | step 1: test_data/TD-TC-008387.step1.auth-only.json; step 2: test_data/TD-TC-008387.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008388 |  | PASS | step 1: test_data/TD-TC-008388.step1.auth-only.json; step 2: test_data/TD-TC-008388.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-008389 |  | PASS | test_data/TD-TC-008389.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008340 |  | PASS | test_data/TD-TC-008340.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008341 |  | PASS | test_data/TD-TC-008341.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008342 |  | PASS | test_data/TD-TC-008342.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008343 |  | PASS | step 1: test_data/TD-TC-008343.step1.auth-only.json; step 2: test_data/TD-TC-008343.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008344 |  | PASS | step 1: test_data/TD-TC-008344.step1.auth-only.json; step 2: test_data/TD-TC-008344.step2.completion.json; step 3: test_data/TD-TC-008344.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008345 |  | PASS | step 1: test_data/TD-TC-008345.step1.auth-only.json; step 2: test_data/TD-TC-008345.step2.completion.json; step 3: test_data/TD-TC-008345.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008346 |  | PASS | step 1: test_data/TD-TC-008346.step1.auth-only.json; step 2: test_data/TD-TC-008346.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008347 |  | PASS | step 1: test_data/TD-TC-008347.step1.auth-only.json; step 2: test_data/TD-TC-008347.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008348 |  | PASS | step 1: test_data/TD-TC-008348.step1.auth-only.json; step 2: test_data/TD-TC-008348.step2.completion.json; step 3: test_data/TD-TC-008348.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008349 |  | PASS | step 1: test_data/TD-TC-008349.step1.auth-only.json; step 2: test_data/TD-TC-008349.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-008351 |  | PASS | step 1: test_data/TD-TC-008351.step1.auth-only.json; step 2: test_data/TD-TC-008351.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request | TC-008418 |  | PASS | test_data/TD-TC-008418.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MANUAL | business_scenario | request | TC-008365 |  | PASS | test_data/TD-TC-008365.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MANUAL | business_scenario | request | TC-008366 |  | PASS | test_data/TD-TC-008366.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MANUAL | business_scenario | request | TC-008367 |  | PASS | test_data/TD-TC-008367.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MANUAL | business_scenario | request | TC-008368 |  | PASS | step 1: test_data/TD-TC-008368.step1.auth-only.json; step 2: test_data/TD-TC-008368.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MANUAL | business_scenario | request | TC-008369 |  | PASS | step 1: test_data/TD-TC-008369.step1.auth-only.json; step 2: test_data/TD-TC-008369.step2.completion.json; step 3: test_data/TD-TC-008369.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MANUAL | business_scenario | request | TC-008370 |  | PASS | step 1: test_data/TD-TC-008370.step1.auth-only.json; step 2: test_data/TD-TC-008370.step2.completion.json; step 3: test_data/TD-TC-008370.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MANUAL | business_scenario | request | TC-008371 |  | PASS | step 1: test_data/TD-TC-008371.step1.auth-only.json; step 2: test_data/TD-TC-008371.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MANUAL | business_scenario | request | TC-008372 |  | PASS | step 1: test_data/TD-TC-008372.step1.auth-only.json; step 2: test_data/TD-TC-008372.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MANUAL | business_scenario | request | TC-008373 |  | PASS | step 1: test_data/TD-TC-008373.step1.auth-only.json; step 2: test_data/TD-TC-008373.step2.completion.json; step 3: test_data/TD-TC-008373.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MANUAL | business_scenario | request | TC-008374 |  | PASS | step 1: test_data/TD-TC-008374.step1.auth-only.json; step 2: test_data/TD-TC-008374.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MANUAL | business_scenario | request | TC-008376 |  | PASS | step 1: test_data/TD-TC-008376.step1.auth-only.json; step 2: test_data/TD-TC-008376.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MANUAL | business_scenario | request | TC-008377 |  | PASS | test_data/TD-TC-008377.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request | TC-008417 |  | PASS | test_data/TD-TC-008417.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008226 |  | PASS | test_data/TD-TC-008226.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008227 |  | PASS | test_data/TD-TC-008227.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008229 |  | PASS | test_data/TD-TC-008229.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008230 |  | PASS | test_data/TD-TC-008230.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008231 |  | PASS | test_data/TD-TC-008231.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008232 |  | PASS | test_data/TD-TC-008232.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008234 |  | PASS | test_data/TD-TC-008234.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008235 |  | PASS | test_data/TD-TC-008235.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008240 |  | PASS | test_data/TD-TC-008240.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008241 |  | PASS | test_data/TD-TC-008241.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008242 |  | PASS | test_data/TD-TC-008242.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008243 |  | PASS | test_data/TD-TC-008243.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008246 |  | PASS | step 1: test_data/TD-TC-008246.step1.purchase.json; step 2: test_data/TD-TC-008246.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008247 |  | PASS | step 1: test_data/TD-TC-008247.step1.purchase.json; step 2: test_data/TD-TC-008247.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008248 |  | PASS | step 1: test_data/TD-TC-008248.step1.purchase.json; step 2: test_data/TD-TC-008248.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008249 |  | PASS | step 1: test_data/TD-TC-008249.step1.purchase.json; step 2: test_data/TD-TC-008249.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008250 |  | PASS | step 1: test_data/TD-TC-008250.step1.purchase.json; step 2: test_data/TD-TC-008250.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008251 |  | PASS | step 1: test_data/TD-TC-008251.step1.purchase.json; step 2: test_data/TD-TC-008251.step2.timeout-reversal.json; step 3: test_data/TD-TC-008251.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008252 |  | PASS | step 1: test_data/TD-TC-008252.step1.purchase.json; step 2: test_data/TD-TC-008252.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008253 |  | PASS | step 1: test_data/TD-TC-008253.step1.purchase.json; step 2: test_data/TD-TC-008253.step2.timeout-reversal.json; step 3: test_data/TD-TC-008253.step3.timeout-reversal.json; step 4: test_data/TD-TC-008253.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008254 |  | PASS | step 1: test_data/TD-TC-008254.step1.purchase.json; step 2: test_data/TD-TC-008254.step2.reversal.json; step 3: test_data/TD-TC-008254.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008255 |  | PASS | step 1: test_data/TD-TC-008255.step1.purchase.json; step 2: test_data/TD-TC-008255.step2.timeout-reversal.json; step 3: test_data/TD-TC-008255.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008256 |  | PASS | step 1: test_data/TD-TC-008256.step1.purchase.json; step 2: test_data/TD-TC-008256.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008259 |  | PASS | test_data/TD-TC-008259.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008260 |  | PASS | test_data/TD-TC-008260.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008262 |  | PASS | test_data/TD-TC-008262.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008302 |  | PASS | test_data/TD-TC-008302.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008303 |  | PASS | test_data/TD-TC-008303.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008305 |  | PASS | test_data/TD-TC-008305.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008306 |  | PASS | test_data/TD-TC-008306.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008307 |  | PASS | test_data/TD-TC-008307.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008308 |  | PASS | test_data/TD-TC-008308.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008310 |  | PASS | test_data/TD-TC-008310.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008311 |  | PASS | test_data/TD-TC-008311.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008316 |  | PASS | test_data/TD-TC-008316.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008317 |  | PASS | test_data/TD-TC-008317.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008318 |  | PASS | test_data/TD-TC-008318.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008319 |  | PASS | test_data/TD-TC-008319.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008322 |  | PASS | test_data/TD-TC-008322.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008323 |  | PASS | step 1: test_data/TD-TC-008323.step1.purchase.json; step 2: test_data/TD-TC-008323.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008324 |  | PASS | step 1: test_data/TD-TC-008324.step1.purchase.json; step 2: test_data/TD-TC-008324.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008325 |  | PASS | step 1: test_data/TD-TC-008325.step1.purchase.json; step 2: test_data/TD-TC-008325.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008326 |  | PASS | step 1: test_data/TD-TC-008326.step1.purchase.json; step 2: test_data/TD-TC-008326.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008327 |  | PASS | step 1: test_data/TD-TC-008327.step1.purchase.json; step 2: test_data/TD-TC-008327.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008328 |  | PASS | step 1: test_data/TD-TC-008328.step1.purchase.json; step 2: test_data/TD-TC-008328.step2.timeout-reversal.json; step 3: test_data/TD-TC-008328.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008329 |  | PASS | step 1: test_data/TD-TC-008329.step1.purchase.json; step 2: test_data/TD-TC-008329.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008330 |  | PASS | step 1: test_data/TD-TC-008330.step1.purchase.json; step 2: test_data/TD-TC-008330.step2.timeout-reversal.json; step 3: test_data/TD-TC-008330.step3.timeout-reversal.json; step 4: test_data/TD-TC-008330.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008331 |  | PASS | step 1: test_data/TD-TC-008331.step1.purchase.json; step 2: test_data/TD-TC-008331.step2.reversal.json; step 3: test_data/TD-TC-008331.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008332 |  | PASS | step 1: test_data/TD-TC-008332.step1.purchase.json; step 2: test_data/TD-TC-008332.step2.timeout-reversal.json; step 3: test_data/TD-TC-008332.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008333 |  | PASS | step 1: test_data/TD-TC-008333.step1.purchase.json; step 2: test_data/TD-TC-008333.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008336 |  | PASS | test_data/TD-TC-008336.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008337 |  | PASS | test_data/TD-TC-008337.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-008339 |  | PASS | test_data/TD-TC-008339.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008180 |  | PASS | test_data/TD-TC-008180.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008181 |  | PASS | test_data/TD-TC-008181.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008183 |  | PASS | test_data/TD-TC-008183.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008184 |  | PASS | test_data/TD-TC-008184.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008185 |  | PASS | test_data/TD-TC-008185.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008186 |  | PASS | test_data/TD-TC-008186.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008188 |  | PASS | test_data/TD-TC-008188.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008189 |  | PASS | test_data/TD-TC-008189.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008195 |  | PASS | test_data/TD-TC-008195.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008196 |  | PASS | test_data/TD-TC-008196.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008197 |  | PASS | test_data/TD-TC-008197.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008198 |  | PASS | test_data/TD-TC-008198.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008199 |  | PASS | test_data/TD-TC-008199.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008202 |  | PASS | test_data/TD-TC-008202.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008203 |  | PASS | test_data/TD-TC-008203.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008204 |  | PASS | step 1: test_data/TD-TC-008204.step1.purchase.json; step 2: test_data/TD-TC-008204.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008205 |  | PASS | step 1: test_data/TD-TC-008205.step1.purchase.json; step 2: test_data/TD-TC-008205.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008206 |  | PASS | step 1: test_data/TD-TC-008206.step1.purchase.json; step 2: test_data/TD-TC-008206.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008207 |  | PASS | step 1: test_data/TD-TC-008207.step1.purchase.json; step 2: test_data/TD-TC-008207.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008208 |  | PASS | step 1: test_data/TD-TC-008208.step1.purchase.json; step 2: test_data/TD-TC-008208.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008209 |  | PASS | step 1: test_data/TD-TC-008209.step1.purchase.json; step 2: test_data/TD-TC-008209.step2.timeout-reversal.json; step 3: test_data/TD-TC-008209.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008210 |  | PASS | step 1: test_data/TD-TC-008210.step1.purchase.json; step 2: test_data/TD-TC-008210.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008211 |  | PASS | step 1: test_data/TD-TC-008211.step1.purchase.json; step 2: test_data/TD-TC-008211.step2.timeout-reversal.json; step 3: test_data/TD-TC-008211.step3.timeout-reversal.json; step 4: test_data/TD-TC-008211.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008212 |  | PASS | step 1: test_data/TD-TC-008212.step1.purchase.json; step 2: test_data/TD-TC-008212.step2.reversal.json; step 3: test_data/TD-TC-008212.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008213 |  | PASS | step 1: test_data/TD-TC-008213.step1.purchase.json; step 2: test_data/TD-TC-008213.step2.timeout-reversal.json; step 3: test_data/TD-TC-008213.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008214 |  | PASS | step 1: test_data/TD-TC-008214.step1.purchase.json; step 2: test_data/TD-TC-008214.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008218 |  | PASS | test_data/TD-TC-008218.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008220 |  | PASS | test_data/TD-TC-008220.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008221 |  | PASS | test_data/TD-TC-008221.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008222 |  | PASS | test_data/TD-TC-008222.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008223 |  | PASS | test_data/TD-TC-008223.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008224 |  | PASS | test_data/TD-TC-008224.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE | business_scenario | request | TC-008225 |  | PASS | test_data/TD-TC-008225.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008263 |  | PASS | test_data/TD-TC-008263.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008264 |  | PASS | test_data/TD-TC-008264.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008266 |  | PASS | test_data/TD-TC-008266.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008267 |  | PASS | test_data/TD-TC-008267.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008268 |  | PASS | test_data/TD-TC-008268.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008269 |  | PASS | test_data/TD-TC-008269.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008271 |  | PASS | test_data/TD-TC-008271.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008272 |  | PASS | test_data/TD-TC-008272.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008278 |  | PASS | test_data/TD-TC-008278.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008279 |  | PASS | test_data/TD-TC-008279.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008280 |  | PASS | test_data/TD-TC-008280.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008281 |  | PASS | test_data/TD-TC-008281.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008284 |  | PASS | test_data/TD-TC-008284.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008285 |  | PASS | step 1: test_data/TD-TC-008285.step1.purchase.json; step 2: test_data/TD-TC-008285.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008286 |  | PASS | step 1: test_data/TD-TC-008286.step1.purchase.json; step 2: test_data/TD-TC-008286.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008287 |  | PASS | step 1: test_data/TD-TC-008287.step1.purchase.json; step 2: test_data/TD-TC-008287.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008288 |  | PASS | step 1: test_data/TD-TC-008288.step1.purchase.json; step 2: test_data/TD-TC-008288.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008289 |  | PASS | step 1: test_data/TD-TC-008289.step1.purchase.json; step 2: test_data/TD-TC-008289.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008290 |  | PASS | step 1: test_data/TD-TC-008290.step1.purchase.json; step 2: test_data/TD-TC-008290.step2.timeout-reversal.json; step 3: test_data/TD-TC-008290.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008291 |  | PASS | step 1: test_data/TD-TC-008291.step1.purchase.json; step 2: test_data/TD-TC-008291.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008292 |  | PASS | step 1: test_data/TD-TC-008292.step1.purchase.json; step 2: test_data/TD-TC-008292.step2.timeout-reversal.json; step 3: test_data/TD-TC-008292.step3.timeout-reversal.json; step 4: test_data/TD-TC-008292.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008293 |  | PASS | step 1: test_data/TD-TC-008293.step1.purchase.json; step 2: test_data/TD-TC-008293.step2.reversal.json; step 3: test_data/TD-TC-008293.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008294 |  | PASS | step 1: test_data/TD-TC-008294.step1.purchase.json; step 2: test_data/TD-TC-008294.step2.timeout-reversal.json; step 3: test_data/TD-TC-008294.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008295 |  | PASS | step 1: test_data/TD-TC-008295.step1.purchase.json; step 2: test_data/TD-TC-008295.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008298 |  | PASS | test_data/TD-TC-008298.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008299 |  | PASS | test_data/TD-TC-008299.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL | business_scenario | request | TC-008301 |  | PASS | test_data/TD-TC-008301.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008397 |  | PASS | test_data/TD-TC-008397.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008398 |  | PASS | test_data/TD-TC-008398.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008399 |  | PASS | step 1: test_data/TD-TC-008399.step1.return.json; step 2: test_data/TD-TC-008399.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008400 |  | PASS | step 1: test_data/TD-TC-008400.step1.return.json; step 2: test_data/TD-TC-008400.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008401 |  | PASS | step 1: test_data/TD-TC-008401.step1.return.json; step 2: test_data/TD-TC-008401.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-008402 |  | PASS | test_data/TD-TC-008402.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-008409 |  | PASS | test_data/TD-TC-008409.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-008410 |  | PASS | test_data/TD-TC-008410.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-008411 |  | PASS | step 1: test_data/TD-TC-008411.step1.return.json; step 2: test_data/TD-TC-008411.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-008412 |  | PASS | step 1: test_data/TD-TC-008412.step1.return.json; step 2: test_data/TD-TC-008412.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-008413 |  | PASS | step 1: test_data/TD-TC-008413.step1.return.json; step 2: test_data/TD-TC-008413.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-008414 |  | PASS | test_data/TD-TC-008414.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MAGSTRIPE | business_scenario | request | TC-008390 |  | PASS | test_data/TD-TC-008390.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MAGSTRIPE | business_scenario | request | TC-008391 |  | PASS | test_data/TD-TC-008391.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MAGSTRIPE | business_scenario | request | TC-008392 |  | PASS | step 1: test_data/TD-TC-008392.step1.return.json; step 2: test_data/TD-TC-008392.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MAGSTRIPE | business_scenario | request | TC-008393 |  | PASS | step 1: test_data/TD-TC-008393.step1.return.json; step 2: test_data/TD-TC-008393.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MAGSTRIPE | business_scenario | request | TC-008394 |  | PASS | step 1: test_data/TD-TC-008394.step1.return.json; step 2: test_data/TD-TC-008394.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MAGSTRIPE | business_scenario | request | TC-008396 |  | PASS | step 1: test_data/TD-TC-008396.step1.return.json; step 2: test_data/TD-TC-008396.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MAGSTRIPE | business_scenario | request | TC-008416 |  | PASS | test_data/TD-TC-008416.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MAGSTRIPE | business_scenario | request | TC-008419 |  | PASS | test_data/TD-TC-008419.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MANUAL | business_scenario | request | TC-008403 |  | PASS | test_data/TD-TC-008403.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MANUAL | business_scenario | request | TC-008404 |  | PASS | test_data/TD-TC-008404.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MANUAL | business_scenario | request | TC-008405 |  | PASS | step 1: test_data/TD-TC-008405.step1.return.json; step 2: test_data/TD-TC-008405.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MANUAL | business_scenario | request | TC-008406 |  | PASS | step 1: test_data/TD-TC-008406.step1.return.json; step 2: test_data/TD-TC-008406.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MANUAL | business_scenario | request | TC-008407 |  | PASS | step 1: test_data/TD-TC-008407.step1.return.json; step 2: test_data/TD-TC-008407.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MANUAL | business_scenario | request | TC-008408 |  | PASS | test_data/TD-TC-008408.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-6A6ECBC2 | BUYPASS ATL105 FleetCor Fleet | TS-ATL105-FLEET-FLEETCOR-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-6A6ECBC2 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 FleetCor Fleet
Segment `UNMAPPED` · Source page 511 · Derivation `business_requirement`

- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008353** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Magnetic Stripe — TC-008353 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008353.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008354** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Magnetic Stripe — TC-008354 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008354.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008355** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Magnetic Stripe — TC-008355 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008355.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008356** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Magnetic Stripe — TC-008356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008356.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008356.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008356.step2.completion.json`
  - **TC-008357** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Magnetic Stripe — TC-008357 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008357.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008357.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008357.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-008357.step3.reversal.json`
  - **TC-008358** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Magnetic Stripe — TC-008358 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008358.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008358.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008358.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008358.step3.timeout-reversal.json`
  - **TC-008359** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Magnetic Stripe — TC-008359 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008359.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008359.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008359.step2.completion.json`
  - **TC-008360** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Magnetic Stripe — TC-008360 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008360.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008360.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008360.step2.completion.json`
  - **TC-008361** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Magnetic Stripe — TC-008361 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008361.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008361.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008361.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008361.step3.totals.json`
  - **TC-008362** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Magnetic Stripe — TC-008362 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008362.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008362.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008362.step2.totals.json`
  - **TC-008363** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Magnetic Stripe — TC-008363 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008363.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008363.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008363.step2.completion.json`
  - **TC-008364** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Magnetic Stripe — TC-008364 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008364.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008415** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Magnetic Stripe — TC-008415 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008415.json` — 5 segments, 42 elements (20 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008378** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Mobile Commerce Device — TC-008378 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008378.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008379** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Mobile Commerce Device — TC-008379 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008379.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008380** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Mobile Commerce Device — TC-008380 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008380.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008381** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Mobile Commerce Device — TC-008381 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008381.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008381.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008381.step2.completion.json`
  - **TC-008382** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Mobile Commerce Device — TC-008382 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008382.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008382.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008382.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-008382.step3.reversal.json`
  - **TC-008383** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Mobile Commerce Device — TC-008383 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008383.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008383.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008383.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008383.step3.timeout-reversal.json`
  - **TC-008384** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Mobile Commerce Device — TC-008384 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008384.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008384.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008384.step2.completion.json`
  - **TC-008385** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Mobile Commerce Device — TC-008385 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008385.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008385.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008385.step2.completion.json`
  - **TC-008386** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Mobile Commerce Device — TC-008386 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008386.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008386.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008386.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008386.step3.totals.json`
  - **TC-008387** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Mobile Commerce Device — TC-008387 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008387.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008387.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008387.step2.totals.json`
  - **TC-008388** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Mobile Commerce Device — TC-008388 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008388.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008388.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008388.step2.completion.json`
  - **TC-008389** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Mobile Commerce Device — TC-008389 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008389.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008340** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Magnetic Stripe — TC-008340 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008340.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008341** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Magnetic Stripe — TC-008341 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008341.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008342** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Magnetic Stripe — TC-008342 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008342.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008343** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Magnetic Stripe — TC-008343 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008343.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008343.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008343.step2.completion.json`
  - **TC-008344** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Magnetic Stripe — TC-008344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008344.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008344.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008344.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-008344.step3.reversal.json`
  - **TC-008345** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Magnetic Stripe — TC-008345 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008345.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008345.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008345.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008345.step3.timeout-reversal.json`
  - **TC-008346** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Magnetic Stripe — TC-008346 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008346.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008346.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008346.step2.completion.json`
  - **TC-008347** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Magnetic Stripe — TC-008347 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008347.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008347.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008347.step2.completion.json`
  - **TC-008348** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Magnetic Stripe — TC-008348 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008348.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008348.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008348.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008348.step3.totals.json`
  - **TC-008349** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Magnetic Stripe — TC-008349 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008349.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008349.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008349.step2.totals.json`
  - **TC-008351** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Magnetic Stripe — TC-008351 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008351.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008351.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008351.step2.completion.json`
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008418** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Magnetic Stripe — TC-008418 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008418.json` — 5 segments, 42 elements (19 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MANUAL** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008365** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Manual / Keyed — TC-008365 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008365.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008366** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Manual / Keyed — TC-008366 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008366.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3083` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008367** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Manual / Keyed — TC-008367 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008367.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008368** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Manual / Keyed — TC-008368 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008368.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008368.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008368.step2.completion.json`
  - **TC-008369** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Manual / Keyed — TC-008369 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008369.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008369.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008369.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-008369.step3.reversal.json`
  - **TC-008370** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Manual / Keyed — TC-008370 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008370.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008370.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008370.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008370.step3.timeout-reversal.json`
  - **TC-008371** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Manual / Keyed — TC-008371 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008371.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008371.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008371.step2.completion.json`
  - **TC-008372** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Manual / Keyed — TC-008372 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008372.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008372.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008372.step2.completion.json`
  - **TC-008373** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Manual / Keyed — TC-008373 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008373.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008373.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008373.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008373.step3.totals.json`
  - **TC-008374** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Manual / Keyed — TC-008374 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008374.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008374.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008374.step2.totals.json`
  - **TC-008376** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Manual / Keyed — TC-008376 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008376.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-008376.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-008376.step2.completion.json`
  - **TC-008377** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Manual / Keyed — TC-008377 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008377.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008417** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Manual / Keyed — TC-008417 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008417.json` — 5 segments, 42 elements (20 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3053` (spec_derived, pNone); `100.SegmentLength = 081` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008226** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008226 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008226.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008227** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008227 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008227.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008229** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008229 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008229.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008230** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008230 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008230.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008231** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008231 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008231.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008232** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008232 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008232.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008234** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008234 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008234.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008235** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008235 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008235.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008240** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008240 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008240.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008241** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008241 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008241.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008242** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008242 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008242.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008243** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008243 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008243.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008246** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008246 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008246.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008246.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-008246.step2.reversal.json`
  - **TC-008247** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008247 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008247.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008247.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008247.step2.timeout-reversal.json`
  - **TC-008248** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008248 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008248.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008248.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-008248.step2.void.json`
  - **TC-008249** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008249 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008249.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008249.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008249.step2.timeout-reversal.json`
  - **TC-008250** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008250 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008250.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008250.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-008250.step2.split-tender.json`
  - **TC-008251** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008251 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008251.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008251.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008251.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-008251.step3.purchase.json`
  - **TC-008252** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008252 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008252.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008252.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008252.step2.timeout-reversal.json`
  - **TC-008253** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008253 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008253.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008253.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008253.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008253.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008253.step4.timeout-reversal.json`
  - **TC-008254** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008254 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008254.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008254.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-008254.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008254.step3.totals.json`
  - **TC-008255** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008255 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008255.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008255.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008255.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008255.step3.totals.json`
  - **TC-008256** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008256 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008256.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008256.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008256.step2.totals.json`
  - **TC-008259** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008259 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008259.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008260** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008260 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008260.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008262** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-008262 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008262.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008302** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008302 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008302.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008303** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008303 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008303.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008305** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008305 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008305.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008306** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008306 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008306.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008307** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008307 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008307.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008308** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008308 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008308.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008310** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008310 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008310.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008311** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008311 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008311.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008316** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008316 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008316.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008317** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008317 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008317.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008318** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008318 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008318.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008319** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008319 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008319.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008322** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008322 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008322.json` — 6 segments, 51 elements (24 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008323** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008323 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008323.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008323.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-008323.step2.reversal.json`
  - **TC-008324** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008324 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008324.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008324.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008324.step2.timeout-reversal.json`
  - **TC-008325** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008325 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008325.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008325.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-008325.step2.void.json`
  - **TC-008326** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008326 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008326.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008326.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008326.step2.timeout-reversal.json`
  - **TC-008327** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008327 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008327.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008327.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-008327.step2.split-tender.json`
  - **TC-008328** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008328 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008328.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008328.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008328.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-008328.step3.purchase.json`
  - **TC-008329** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008329 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008329.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008329.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008329.step2.timeout-reversal.json`
  - **TC-008330** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008330 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008330.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008330.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008330.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008330.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008330.step4.timeout-reversal.json`
  - **TC-008331** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008331 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008331.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008331.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-008331.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008331.step3.totals.json`
  - **TC-008332** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008332 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008332.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008332.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008332.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008332.step3.totals.json`
  - **TC-008333** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008333 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008333.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008333.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008333.step2.totals.json`
  - **TC-008336** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008336 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008336.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008337** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008337 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008337.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008339** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-008339 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008339.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008180** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008180 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008180.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008181** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008181 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008181.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008183** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008183 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008183.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008184** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008184 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008184.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008185** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008185 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008185.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008186** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008186 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008186.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008188** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008188 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008188.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008189** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008189 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008189.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008195** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008195 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008195.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008196** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008196 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008196.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008197** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008197 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008197.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008198** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008198 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008198.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008199** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008199 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008199.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008202** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008202 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008202.json` — 5 segments, 52 elements (24 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008203** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008203 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008203.json` — 5 segments, 49 elements (21 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008204** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008204 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008204.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008204.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-008204.step2.reversal.json`
  - **TC-008205** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008205 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008205.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008205.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008205.step2.timeout-reversal.json`
  - **TC-008206** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008206 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008206.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008206.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-008206.step2.void.json`
  - **TC-008207** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008207 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008207.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008207.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008207.step2.timeout-reversal.json`
  - **TC-008208** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008208 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008208.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008208.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-008208.step2.split-tender.json`
  - **TC-008209** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008209 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008209.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008209.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008209.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-008209.step3.purchase.json`
  - **TC-008210** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008210 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008210.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008210.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008210.step2.timeout-reversal.json`
  - **TC-008211** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008211 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008211.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008211.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008211.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008211.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008211.step4.timeout-reversal.json`
  - **TC-008212** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008212 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008212.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008212.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-008212.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008212.step3.totals.json`
  - **TC-008213** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008213 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008213.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008213.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008213.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008213.step3.totals.json`
  - **TC-008214** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008214 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008214.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008214.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008214.step2.totals.json`
  - **TC-008218** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008218 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008218.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008220** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008220 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008220.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008221** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008221 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008221.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008222** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008222 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008222.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008223** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008223 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008223.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008224** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008224 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008224.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008225** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe — TC-008225 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008225.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008263** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008263 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008263.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008264** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008264 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008264.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0083` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008266** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008266 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008266.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008267** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008267 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008267.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008268** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008268 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008268.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008269** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008269 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008269.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008271** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008271 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008271.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008272** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008272 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008272.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008278** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008278 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008278.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008279** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008279 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008279.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008280** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008280 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008280.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008281** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008281 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008281.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008284** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008284 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008284.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008285** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008285 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008285.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008285.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-008285.step2.reversal.json`
  - **TC-008286** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008286 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008286.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008286.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008286.step2.timeout-reversal.json`
  - **TC-008287** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008287 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008287.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008287.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-008287.step2.void.json`
  - **TC-008288** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008288 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008288.step1.purchase.json` — 5 segments, 98 elements (46 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008288.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008288.step2.timeout-reversal.json`
  - **TC-008289** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008289 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008289.step1.purchase.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008289.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-008289.step2.split-tender.json`
  - **TC-008290** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008290 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008290.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008290.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008290.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-008290.step3.purchase.json`
  - **TC-008291** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008291 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008291.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008291.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008291.step2.timeout-reversal.json`
  - **TC-008292** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008292 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008292.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008292.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008292.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008292.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008292.step4.timeout-reversal.json`
  - **TC-008293** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008293 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008293.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008293.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-008293.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008293.step3.totals.json`
  - **TC-008294** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008294 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008294.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008294.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-008294.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-008294.step3.totals.json`
  - **TC-008295** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008295 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008295.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-008295.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008295.step2.totals.json`
  - **TC-008298** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008298 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008298.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008299** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008299 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008299.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008301** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed — TC-008301 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008301.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008397** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Magnetic Stripe — TC-008397 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008397.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008398** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Magnetic Stripe — TC-008398 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008398.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008399** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Magnetic Stripe — TC-008399 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008399.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008399.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-008399.step2.reversal.json`
  - **TC-008400** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Magnetic Stripe — TC-008400 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008400.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008400.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-008400.step2.reversal.json`
  - **TC-008401** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Magnetic Stripe — TC-008401 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008401.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008401.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008401.step2.totals.json`
  - **TC-008402** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Magnetic Stripe — TC-008402 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008402.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008409** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-008409 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008409.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008410** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-008410 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008410.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008411** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-008411 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008411.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008411.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-008411.step2.reversal.json`
  - **TC-008412** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-008412 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008412.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008412.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-008412.step2.reversal.json`
  - **TC-008413** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-008413 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008413.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008413.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008413.step2.totals.json`
  - **TC-008414** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-008414 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008414.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-RETURN-MAGSTRIPE** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008390** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Magnetic Stripe — TC-008390 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008390.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008391** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Magnetic Stripe — TC-008391 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008391.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7083` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-008392** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Magnetic Stripe — TC-008392 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008392.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008392.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-008392.step2.reversal.json`
  - **TC-008393** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Magnetic Stripe — TC-008393 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008393.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008393.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-008393.step2.reversal.json`
  - **TC-008394** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Magnetic Stripe — TC-008394 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008394.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008394.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008394.step2.totals.json`
  - **TC-008396** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Magnetic Stripe — TC-008396 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008396.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008396.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-008396.step2.void-return.json`
  - **TC-008416** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Magnetic Stripe — TC-008416 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008416.json` — 5 segments, 41 elements (19 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-008419** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Magnetic Stripe — TC-008419 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008419.json` — 5 segments, 41 elements (19 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 114` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-RETURN-MANUAL** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-008403** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Manual / Keyed — TC-008403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008403.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008404** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Manual / Keyed — TC-008404 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008404.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7083` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-008405** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Manual / Keyed — TC-008405 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008405.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008405.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-008405.step2.reversal.json`
  - **TC-008406** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Manual / Keyed — TC-008406 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008406.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008406.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-008406.step2.reversal.json`
  - **TC-008407** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Manual / Keyed — TC-008407 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008407.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-008407.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-008407.step2.totals.json`
  - **TC-008408** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Manual / Keyed — TC-008408 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-008408.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7053` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-FLEETCOR-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-FLEETCOR-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 FleetCor Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
