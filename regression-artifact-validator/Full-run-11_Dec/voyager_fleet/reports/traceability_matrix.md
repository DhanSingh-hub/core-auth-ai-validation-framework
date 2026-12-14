# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-5a42950022` · Filter `full-atl105` · Selection `{"network": ["VOYAGER"], "platform": ["BUYPASS"], "program": ["FLEET"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T15:38:51.150443+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T15:38:57.979674+00:00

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
| Total scenarios / test cases | 154 / 288 |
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
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025208 |  | PASS | test_data/TD-TC-025208.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025210 |  | PASS | test_data/TD-TC-025210.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025211 |  | PASS | test_data/TD-TC-025211.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025212 |  | PASS | test_data/TD-TC-025212.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025213 |  | PASS | test_data/TD-TC-025213.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025215 |  | PASS | test_data/TD-TC-025215.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025216 |  | PASS | test_data/TD-TC-025216.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025221 |  | PASS | test_data/TD-TC-025221.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025222 |  | PASS | test_data/TD-TC-025222.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025223 |  | PASS | test_data/TD-TC-025223.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025224 |  | PASS | test_data/TD-TC-025224.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025227 |  | PASS | step 1: test_data/TD-TC-025227.step1.auth-only.json; step 2: test_data/TD-TC-025227.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025228 |  | PASS | step 1: test_data/TD-TC-025228.step1.auth-only.json; step 2: test_data/TD-TC-025228.step2.completion.json; step 3: test_data/TD-TC-025228.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025229 |  | PASS | step 1: test_data/TD-TC-025229.step1.auth-only.json; step 2: test_data/TD-TC-025229.step2.completion.json; step 3: test_data/TD-TC-025229.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025230 |  | PASS | step 1: test_data/TD-TC-025230.step1.auth-only.json; step 2: test_data/TD-TC-025230.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025231 |  | PASS | step 1: test_data/TD-TC-025231.step1.auth-only.json; step 2: test_data/TD-TC-025231.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025232 |  | PASS | step 1: test_data/TD-TC-025232.step1.auth-only.json; step 2: test_data/TD-TC-025232.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025233 |  | PASS | step 1: test_data/TD-TC-025233.step1.auth-only.json; step 2: test_data/TD-TC-025233.step2.completion.json; step 3: test_data/TD-TC-025233.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025234 |  | PASS | step 1: test_data/TD-TC-025234.step1.auth-only.json; step 2: test_data/TD-TC-025234.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025236 |  | PASS | step 1: test_data/TD-TC-025236.step1.auth-only.json; step 2: test_data/TD-TC-025236.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025237 |  | PASS | test_data/TD-TC-025237.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025238 |  | PASS | test_data/TD-TC-025238.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025240 |  | PASS | test_data/TD-TC-025240.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025308 |  | PASS | test_data/TD-TC-025308.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025310 |  | PASS | test_data/TD-TC-025310.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025311 |  | PASS | test_data/TD-TC-025311.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025312 |  | PASS | test_data/TD-TC-025312.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025313 |  | PASS | test_data/TD-TC-025313.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025315 |  | PASS | test_data/TD-TC-025315.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025316 |  | PASS | test_data/TD-TC-025316.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025321 |  | PASS | test_data/TD-TC-025321.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025322 |  | PASS | test_data/TD-TC-025322.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025323 |  | PASS | test_data/TD-TC-025323.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025324 |  | PASS | test_data/TD-TC-025324.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025327 |  | PASS | test_data/TD-TC-025327.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025328 |  | PASS | step 1: test_data/TD-TC-025328.step1.auth-only.json; step 2: test_data/TD-TC-025328.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025329 |  | PASS | step 1: test_data/TD-TC-025329.step1.auth-only.json; step 2: test_data/TD-TC-025329.step2.completion.json; step 3: test_data/TD-TC-025329.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025330 |  | PASS | step 1: test_data/TD-TC-025330.step1.auth-only.json; step 2: test_data/TD-TC-025330.step2.completion.json; step 3: test_data/TD-TC-025330.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025331 |  | PASS | step 1: test_data/TD-TC-025331.step1.auth-only.json; step 2: test_data/TD-TC-025331.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025332 |  | PASS | step 1: test_data/TD-TC-025332.step1.auth-only.json; step 2: test_data/TD-TC-025332.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025333 |  | PASS | step 1: test_data/TD-TC-025333.step1.auth-only.json; step 2: test_data/TD-TC-025333.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025334 |  | PASS | step 1: test_data/TD-TC-025334.step1.auth-only.json; step 2: test_data/TD-TC-025334.step2.completion.json; step 3: test_data/TD-TC-025334.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025335 |  | PASS | step 1: test_data/TD-TC-025335.step1.auth-only.json; step 2: test_data/TD-TC-025335.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025337 |  | PASS | step 1: test_data/TD-TC-025337.step1.auth-only.json; step 2: test_data/TD-TC-025337.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025338 |  | PASS | test_data/TD-TC-025338.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025339 |  | PASS | test_data/TD-TC-025339.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-025341 |  | PASS | test_data/TD-TC-025341.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025094 |  | PASS | test_data/TD-TC-025094.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025096 |  | PASS | test_data/TD-TC-025096.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025097 |  | PASS | test_data/TD-TC-025097.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025098 |  | PASS | test_data/TD-TC-025098.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025099 |  | PASS | test_data/TD-TC-025099.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025101 |  | PASS | test_data/TD-TC-025101.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025102 |  | PASS | test_data/TD-TC-025102.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025107 |  | PASS | test_data/TD-TC-025107.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025108 |  | PASS | test_data/TD-TC-025108.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025109 |  | PASS | test_data/TD-TC-025109.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025110 |  | PASS | test_data/TD-TC-025110.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025111 |  | PASS | test_data/TD-TC-025111.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025112 |  | PASS | test_data/TD-TC-025112.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025116 |  | PASS | test_data/TD-TC-025116.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025117 |  | PASS | test_data/TD-TC-025117.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025118 |  | PASS | step 1: test_data/TD-TC-025118.step1.auth-only.json; step 2: test_data/TD-TC-025118.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025119 |  | PASS | step 1: test_data/TD-TC-025119.step1.auth-only.json; step 2: test_data/TD-TC-025119.step2.completion.json; step 3: test_data/TD-TC-025119.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025120 |  | PASS | step 1: test_data/TD-TC-025120.step1.auth-only.json; step 2: test_data/TD-TC-025120.step2.completion.json; step 3: test_data/TD-TC-025120.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025121 |  | PASS | step 1: test_data/TD-TC-025121.step1.auth-only.json; step 2: test_data/TD-TC-025121.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025122 |  | PASS | step 1: test_data/TD-TC-025122.step1.auth-only.json; step 2: test_data/TD-TC-025122.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025123 |  | PASS | step 1: test_data/TD-TC-025123.step1.auth-only.json; step 2: test_data/TD-TC-025123.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025124 |  | PASS | step 1: test_data/TD-TC-025124.step1.auth-only.json; step 2: test_data/TD-TC-025124.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025125 |  | PASS | step 1: test_data/TD-TC-025125.step1.auth-only.json; step 2: test_data/TD-TC-025125.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025126 |  | PASS | step 1: test_data/TD-TC-025126.step1.auth-only.json; step 2: test_data/TD-TC-025126.step2.completion.json; step 3: test_data/TD-TC-025126.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025127 |  | PASS | step 1: test_data/TD-TC-025127.step1.auth-only.json; step 2: test_data/TD-TC-025127.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025129 |  | PASS | step 1: test_data/TD-TC-025129.step1.auth-only.json; step 2: test_data/TD-TC-025129.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025131 |  | PASS | test_data/TD-TC-025131.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025133 |  | PASS | test_data/TD-TC-025133.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025134 |  | PASS | test_data/TD-TC-025134.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025135 |  | PASS | test_data/TD-TC-025135.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025136 |  | PASS | test_data/TD-TC-025136.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025137 |  | PASS | test_data/TD-TC-025137.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025138 |  | PASS | test_data/TD-TC-025138.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-025381 |  | PASS | test_data/TD-TC-025381.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025139 |  | PASS | test_data/TD-TC-025139.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025141 |  | PASS | test_data/TD-TC-025141.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025142 |  | PASS | test_data/TD-TC-025142.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025143 |  | PASS | test_data/TD-TC-025143.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025144 |  | PASS | test_data/TD-TC-025144.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025146 |  | PASS | test_data/TD-TC-025146.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025147 |  | PASS | test_data/TD-TC-025147.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025152 |  | PASS | test_data/TD-TC-025152.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025153 |  | PASS | test_data/TD-TC-025153.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025154 |  | PASS | test_data/TD-TC-025154.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025155 |  | PASS | test_data/TD-TC-025155.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025159 |  | PASS | step 1: test_data/TD-TC-025159.step1.auth-only.json; step 2: test_data/TD-TC-025159.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025160 |  | PASS | step 1: test_data/TD-TC-025160.step1.auth-only.json; step 2: test_data/TD-TC-025160.step2.completion.json; step 3: test_data/TD-TC-025160.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025161 |  | PASS | step 1: test_data/TD-TC-025161.step1.auth-only.json; step 2: test_data/TD-TC-025161.step2.completion.json; step 3: test_data/TD-TC-025161.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025162 |  | PASS | step 1: test_data/TD-TC-025162.step1.auth-only.json; step 2: test_data/TD-TC-025162.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025163 |  | PASS | step 1: test_data/TD-TC-025163.step1.auth-only.json; step 2: test_data/TD-TC-025163.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025164 |  | PASS | step 1: test_data/TD-TC-025164.step1.auth-only.json; step 2: test_data/TD-TC-025164.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025165 |  | PASS | step 1: test_data/TD-TC-025165.step1.auth-only.json; step 2: test_data/TD-TC-025165.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025166 |  | PASS | step 1: test_data/TD-TC-025166.step1.auth-only.json; step 2: test_data/TD-TC-025166.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025167 |  | PASS | step 1: test_data/TD-TC-025167.step1.auth-only.json; step 2: test_data/TD-TC-025167.step2.completion.json; step 3: test_data/TD-TC-025167.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025168 |  | PASS | step 1: test_data/TD-TC-025168.step1.auth-only.json; step 2: test_data/TD-TC-025168.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025170 |  | PASS | step 1: test_data/TD-TC-025170.step1.auth-only.json; step 2: test_data/TD-TC-025170.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025172 |  | PASS | test_data/TD-TC-025172.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025174 |  | PASS | test_data/TD-TC-025174.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-025380 |  | PASS | test_data/TD-TC-025380.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025275 |  | PASS | test_data/TD-TC-025275.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025277 |  | PASS | test_data/TD-TC-025277.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025278 |  | PASS | test_data/TD-TC-025278.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025279 |  | PASS | test_data/TD-TC-025279.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025280 |  | PASS | test_data/TD-TC-025280.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025282 |  | PASS | test_data/TD-TC-025282.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025283 |  | PASS | test_data/TD-TC-025283.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025288 |  | PASS | test_data/TD-TC-025288.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025289 |  | PASS | test_data/TD-TC-025289.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025290 |  | PASS | test_data/TD-TC-025290.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025291 |  | PASS | test_data/TD-TC-025291.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025294 |  | PASS | step 1: test_data/TD-TC-025294.step1.auth-only.json; step 2: test_data/TD-TC-025294.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025295 |  | PASS | step 1: test_data/TD-TC-025295.step1.auth-only.json; step 2: test_data/TD-TC-025295.step2.completion.json; step 3: test_data/TD-TC-025295.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025296 |  | PASS | step 1: test_data/TD-TC-025296.step1.auth-only.json; step 2: test_data/TD-TC-025296.step2.completion.json; step 3: test_data/TD-TC-025296.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025297 |  | PASS | step 1: test_data/TD-TC-025297.step1.auth-only.json; step 2: test_data/TD-TC-025297.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025298 |  | PASS | step 1: test_data/TD-TC-025298.step1.auth-only.json; step 2: test_data/TD-TC-025298.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025299 |  | PASS | step 1: test_data/TD-TC-025299.step1.auth-only.json; step 2: test_data/TD-TC-025299.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025300 |  | PASS | step 1: test_data/TD-TC-025300.step1.auth-only.json; step 2: test_data/TD-TC-025300.step2.completion.json; step 3: test_data/TD-TC-025300.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025301 |  | PASS | step 1: test_data/TD-TC-025301.step1.auth-only.json; step 2: test_data/TD-TC-025301.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025303 |  | PASS | step 1: test_data/TD-TC-025303.step1.auth-only.json; step 2: test_data/TD-TC-025303.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025304 |  | PASS | test_data/TD-TC-025304.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025305 |  | PASS | test_data/TD-TC-025305.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-025307 |  | PASS | test_data/TD-TC-025307.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025175 |  | PASS | test_data/TD-TC-025175.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025177 |  | PASS | test_data/TD-TC-025177.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025178 |  | PASS | test_data/TD-TC-025178.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025179 |  | PASS | test_data/TD-TC-025179.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025180 |  | PASS | test_data/TD-TC-025180.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025182 |  | PASS | test_data/TD-TC-025182.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025183 |  | PASS | test_data/TD-TC-025183.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025188 |  | PASS | test_data/TD-TC-025188.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025189 |  | PASS | test_data/TD-TC-025189.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025190 |  | PASS | test_data/TD-TC-025190.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025191 |  | PASS | test_data/TD-TC-025191.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025194 |  | PASS | step 1: test_data/TD-TC-025194.step1.auth-only.json; step 2: test_data/TD-TC-025194.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025195 |  | PASS | step 1: test_data/TD-TC-025195.step1.auth-only.json; step 2: test_data/TD-TC-025195.step2.completion.json; step 3: test_data/TD-TC-025195.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025196 |  | PASS | step 1: test_data/TD-TC-025196.step1.auth-only.json; step 2: test_data/TD-TC-025196.step2.completion.json; step 3: test_data/TD-TC-025196.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025197 |  | PASS | step 1: test_data/TD-TC-025197.step1.auth-only.json; step 2: test_data/TD-TC-025197.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025198 |  | PASS | step 1: test_data/TD-TC-025198.step1.auth-only.json; step 2: test_data/TD-TC-025198.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025199 |  | PASS | step 1: test_data/TD-TC-025199.step1.auth-only.json; step 2: test_data/TD-TC-025199.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025200 |  | PASS | step 1: test_data/TD-TC-025200.step1.auth-only.json; step 2: test_data/TD-TC-025200.step2.completion.json; step 3: test_data/TD-TC-025200.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025201 |  | PASS | step 1: test_data/TD-TC-025201.step1.auth-only.json; step 2: test_data/TD-TC-025201.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025203 |  | PASS | step 1: test_data/TD-TC-025203.step1.auth-only.json; step 2: test_data/TD-TC-025203.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025205 |  | PASS | test_data/TD-TC-025205.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-025207 |  | PASS | test_data/TD-TC-025207.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL | business_scenario | request | TC-025241 |  | PASS | test_data/TD-TC-025241.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL | business_scenario | request | TC-025243 |  | PASS | test_data/TD-TC-025243.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL | business_scenario | request | TC-025244 |  | PASS | test_data/TD-TC-025244.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL | business_scenario | request | TC-025245 |  | PASS | test_data/TD-TC-025245.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL | business_scenario | request | TC-025246 |  | PASS | test_data/TD-TC-025246.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL | business_scenario | request | TC-025248 |  | PASS | test_data/TD-TC-025248.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL | business_scenario | request | TC-025249 |  | PASS | test_data/TD-TC-025249.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL | business_scenario | request | TC-025254 |  | PASS | test_data/TD-TC-025254.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL | business_scenario | request | TC-025255 |  | PASS | test_data/TD-TC-025255.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL | business_scenario | request | TC-025256 |  | PASS | test_data/TD-TC-025256.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL | business_scenario | request | TC-025257 |  | PASS | test_data/TD-TC-025257.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL | business_scenario | request | TC-025260 |  | PASS | test_data/TD-TC-025260.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL | business_scenario | request | TC-025261 |  | PASS | step 1: test_data/TD-TC-025261.step1.auth-only.json; step 2: test_data/TD-TC-025261.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL | business_scenario | request | TC-025262 |  | PASS | step 1: test_data/TD-TC-025262.step1.auth-only.json; step 2: test_data/TD-TC-025262.step2.completion.json; step 3: test_data/TD-TC-025262.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL | business_scenario | request | TC-025263 |  | PASS | step 1: test_data/TD-TC-025263.step1.auth-only.json; step 2: test_data/TD-TC-025263.step2.completion.json; step 3: test_data/TD-TC-025263.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL | business_scenario | request | TC-025264 |  | PASS | step 1: test_data/TD-TC-025264.step1.auth-only.json; step 2: test_data/TD-TC-025264.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL | business_scenario | request | TC-025265 |  | PASS | step 1: test_data/TD-TC-025265.step1.auth-only.json; step 2: test_data/TD-TC-025265.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL | business_scenario | request | TC-025266 |  | PASS | step 1: test_data/TD-TC-025266.step1.auth-only.json; step 2: test_data/TD-TC-025266.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL | business_scenario | request | TC-025267 |  | PASS | step 1: test_data/TD-TC-025267.step1.auth-only.json; step 2: test_data/TD-TC-025267.step2.completion.json; step 3: test_data/TD-TC-025267.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL | business_scenario | request | TC-025268 |  | PASS | step 1: test_data/TD-TC-025268.step1.auth-only.json; step 2: test_data/TD-TC-025268.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL | business_scenario | request | TC-025270 |  | PASS | step 1: test_data/TD-TC-025270.step1.auth-only.json; step 2: test_data/TD-TC-025270.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL | business_scenario | request | TC-025271 |  | PASS | test_data/TD-TC-025271.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL | business_scenario | request | TC-025272 |  | PASS | test_data/TD-TC-025272.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL | business_scenario | request | TC-025274 |  | PASS | test_data/TD-TC-025274.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025048 |  | PASS | test_data/TD-TC-025048.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025050 |  | PASS | step 1: test_data/TD-TC-025050.step1.purchase.json; step 2: test_data/TD-TC-025050.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025051 |  | PASS | step 1: test_data/TD-TC-025051.step1.purchase.json; step 2: test_data/TD-TC-025051.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025052 |  | PASS | step 1: test_data/TD-TC-025052.step1.purchase.json; step 2: test_data/TD-TC-025052.step2.timeout-reversal.json; step 3: test_data/TD-TC-025052.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025053 |  | PASS | step 1: test_data/TD-TC-025053.step1.purchase.json; step 2: test_data/TD-TC-025053.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025054 |  | PASS | step 1: test_data/TD-TC-025054.step1.purchase.json; step 2: test_data/TD-TC-025054.step2.timeout-reversal.json; step 3: test_data/TD-TC-025054.step3.timeout-reversal.json; step 4: test_data/TD-TC-025054.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025055 |  | PASS | step 1: test_data/TD-TC-025055.step1.purchase.json; step 2: test_data/TD-TC-025055.step2.reversal.json; step 3: test_data/TD-TC-025055.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025056 |  | PASS | step 1: test_data/TD-TC-025056.step1.purchase.json; step 2: test_data/TD-TC-025056.step2.timeout-reversal.json; step 3: test_data/TD-TC-025056.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025057 |  | PASS | step 1: test_data/TD-TC-025057.step1.purchase.json; step 2: test_data/TD-TC-025057.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025059 |  | PASS | test_data/TD-TC-025059.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025083 |  | PASS | test_data/TD-TC-025083.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025085 |  | PASS | step 1: test_data/TD-TC-025085.step1.purchase.json; step 2: test_data/TD-TC-025085.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025086 |  | PASS | step 1: test_data/TD-TC-025086.step1.purchase.json; step 2: test_data/TD-TC-025086.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025087 |  | PASS | step 1: test_data/TD-TC-025087.step1.purchase.json; step 2: test_data/TD-TC-025087.step2.timeout-reversal.json; step 3: test_data/TD-TC-025087.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025088 |  | PASS | step 1: test_data/TD-TC-025088.step1.purchase.json; step 2: test_data/TD-TC-025088.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025089 |  | PASS | step 1: test_data/TD-TC-025089.step1.purchase.json; step 2: test_data/TD-TC-025089.step2.timeout-reversal.json; step 3: test_data/TD-TC-025089.step3.timeout-reversal.json; step 4: test_data/TD-TC-025089.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025090 |  | PASS | step 1: test_data/TD-TC-025090.step1.purchase.json; step 2: test_data/TD-TC-025090.step2.reversal.json; step 3: test_data/TD-TC-025090.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025091 |  | PASS | step 1: test_data/TD-TC-025091.step1.purchase.json; step 2: test_data/TD-TC-025091.step2.timeout-reversal.json; step 3: test_data/TD-TC-025091.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025092 |  | PASS | step 1: test_data/TD-TC-025092.step1.purchase.json; step 2: test_data/TD-TC-025092.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-025093 |  | PASS | test_data/TD-TC-025093.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025009 |  | PASS | test_data/TD-TC-025009.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025012 |  | PASS | step 1: test_data/TD-TC-025012.step1.purchase.json; step 2: test_data/TD-TC-025012.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025013 |  | PASS | step 1: test_data/TD-TC-025013.step1.purchase.json; step 2: test_data/TD-TC-025013.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025014 |  | PASS | step 1: test_data/TD-TC-025014.step1.purchase.json; step 2: test_data/TD-TC-025014.step2.timeout-reversal.json; step 3: test_data/TD-TC-025014.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025015 |  | PASS | step 1: test_data/TD-TC-025015.step1.purchase.json; step 2: test_data/TD-TC-025015.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025016 |  | PASS | step 1: test_data/TD-TC-025016.step1.purchase.json; step 2: test_data/TD-TC-025016.step2.timeout-reversal.json; step 3: test_data/TD-TC-025016.step3.timeout-reversal.json; step 4: test_data/TD-TC-025016.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025017 |  | PASS | step 1: test_data/TD-TC-025017.step1.purchase.json; step 2: test_data/TD-TC-025017.step2.reversal.json; step 3: test_data/TD-TC-025017.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025018 |  | PASS | step 1: test_data/TD-TC-025018.step1.purchase.json; step 2: test_data/TD-TC-025018.step2.timeout-reversal.json; step 3: test_data/TD-TC-025018.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025019 |  | PASS | step 1: test_data/TD-TC-025019.step1.purchase.json; step 2: test_data/TD-TC-025019.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025020 |  | PASS | test_data/TD-TC-025020.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT | business_scenario | request | TC-025388 |  | PASS | test_data/TD-TC-025388.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request | TC-025384 |  | PASS | test_data/TD-TC-025384.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request | TC-025390 |  | PASS | test_data/TD-TC-025390.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025023 |  | PASS | test_data/TD-TC-025023.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025025 |  | PASS | step 1: test_data/TD-TC-025025.step1.purchase.json; step 2: test_data/TD-TC-025025.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025026 |  | PASS | step 1: test_data/TD-TC-025026.step1.purchase.json; step 2: test_data/TD-TC-025026.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025027 |  | PASS | step 1: test_data/TD-TC-025027.step1.purchase.json; step 2: test_data/TD-TC-025027.step2.timeout-reversal.json; step 3: test_data/TD-TC-025027.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025028 |  | PASS | step 1: test_data/TD-TC-025028.step1.purchase.json; step 2: test_data/TD-TC-025028.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025029 |  | PASS | step 1: test_data/TD-TC-025029.step1.purchase.json; step 2: test_data/TD-TC-025029.step2.timeout-reversal.json; step 3: test_data/TD-TC-025029.step3.timeout-reversal.json; step 4: test_data/TD-TC-025029.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025030 |  | PASS | step 1: test_data/TD-TC-025030.step1.purchase.json; step 2: test_data/TD-TC-025030.step2.reversal.json; step 3: test_data/TD-TC-025030.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025031 |  | PASS | step 1: test_data/TD-TC-025031.step1.purchase.json; step 2: test_data/TD-TC-025031.step2.timeout-reversal.json; step 3: test_data/TD-TC-025031.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025032 |  | PASS | step 1: test_data/TD-TC-025032.step1.purchase.json; step 2: test_data/TD-TC-025032.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025033 |  | PASS | test_data/TD-TC-025033.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-025387 |  | PASS | test_data/TD-TC-025387.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request | TC-025383 |  | PASS | test_data/TD-TC-025383.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025072 |  | PASS | test_data/TD-TC-025072.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025074 |  | PASS | step 1: test_data/TD-TC-025074.step1.purchase.json; step 2: test_data/TD-TC-025074.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025075 |  | PASS | step 1: test_data/TD-TC-025075.step1.purchase.json; step 2: test_data/TD-TC-025075.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025076 |  | PASS | step 1: test_data/TD-TC-025076.step1.purchase.json; step 2: test_data/TD-TC-025076.step2.timeout-reversal.json; step 3: test_data/TD-TC-025076.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025077 |  | PASS | step 1: test_data/TD-TC-025077.step1.purchase.json; step 2: test_data/TD-TC-025077.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025078 |  | PASS | step 1: test_data/TD-TC-025078.step1.purchase.json; step 2: test_data/TD-TC-025078.step2.timeout-reversal.json; step 3: test_data/TD-TC-025078.step3.timeout-reversal.json; step 4: test_data/TD-TC-025078.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025079 |  | PASS | step 1: test_data/TD-TC-025079.step1.purchase.json; step 2: test_data/TD-TC-025079.step2.reversal.json; step 3: test_data/TD-TC-025079.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025080 |  | PASS | step 1: test_data/TD-TC-025080.step1.purchase.json; step 2: test_data/TD-TC-025080.step2.timeout-reversal.json; step 3: test_data/TD-TC-025080.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025081 |  | PASS | step 1: test_data/TD-TC-025081.step1.purchase.json; step 2: test_data/TD-TC-025081.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-025082 |  | PASS | test_data/TD-TC-025082.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025036 |  | PASS | test_data/TD-TC-025036.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025039 |  | PASS | step 1: test_data/TD-TC-025039.step1.purchase.json; step 2: test_data/TD-TC-025039.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025040 |  | PASS | step 1: test_data/TD-TC-025040.step1.purchase.json; step 2: test_data/TD-TC-025040.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025041 |  | PASS | step 1: test_data/TD-TC-025041.step1.purchase.json; step 2: test_data/TD-TC-025041.step2.timeout-reversal.json; step 3: test_data/TD-TC-025041.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025042 |  | PASS | step 1: test_data/TD-TC-025042.step1.purchase.json; step 2: test_data/TD-TC-025042.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025043 |  | PASS | step 1: test_data/TD-TC-025043.step1.purchase.json; step 2: test_data/TD-TC-025043.step2.timeout-reversal.json; step 3: test_data/TD-TC-025043.step3.timeout-reversal.json; step 4: test_data/TD-TC-025043.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025044 |  | PASS | step 1: test_data/TD-TC-025044.step1.purchase.json; step 2: test_data/TD-TC-025044.step2.reversal.json; step 3: test_data/TD-TC-025044.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025045 |  | PASS | step 1: test_data/TD-TC-025045.step1.purchase.json; step 2: test_data/TD-TC-025045.step2.timeout-reversal.json; step 3: test_data/TD-TC-025045.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE | business_scenario | request | TC-025046 |  | PASS | step 1: test_data/TD-TC-025046.step1.purchase.json; step 2: test_data/TD-TC-025046.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL | business_scenario | request | TC-025060 |  | PASS | test_data/TD-TC-025060.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL | business_scenario | request | TC-025063 |  | PASS | step 1: test_data/TD-TC-025063.step1.purchase.json; step 2: test_data/TD-TC-025063.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL | business_scenario | request | TC-025064 |  | PASS | step 1: test_data/TD-TC-025064.step1.purchase.json; step 2: test_data/TD-TC-025064.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL | business_scenario | request | TC-025065 |  | PASS | step 1: test_data/TD-TC-025065.step1.purchase.json; step 2: test_data/TD-TC-025065.step2.timeout-reversal.json; step 3: test_data/TD-TC-025065.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL | business_scenario | request | TC-025066 |  | PASS | step 1: test_data/TD-TC-025066.step1.purchase.json; step 2: test_data/TD-TC-025066.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL | business_scenario | request | TC-025067 |  | PASS | step 1: test_data/TD-TC-025067.step1.purchase.json; step 2: test_data/TD-TC-025067.step2.timeout-reversal.json; step 3: test_data/TD-TC-025067.step3.timeout-reversal.json; step 4: test_data/TD-TC-025067.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL | business_scenario | request | TC-025068 |  | PASS | step 1: test_data/TD-TC-025068.step1.purchase.json; step 2: test_data/TD-TC-025068.step2.reversal.json; step 3: test_data/TD-TC-025068.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL | business_scenario | request | TC-025069 |  | PASS | step 1: test_data/TD-TC-025069.step1.purchase.json; step 2: test_data/TD-TC-025069.step2.timeout-reversal.json; step 3: test_data/TD-TC-025069.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL | business_scenario | request | TC-025070 |  | PASS | step 1: test_data/TD-TC-025070.step1.purchase.json; step 2: test_data/TD-TC-025070.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL | business_scenario | request | TC-025071 |  | PASS | test_data/TD-TC-025071.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025360 |  | PASS | test_data/TD-TC-025360.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025361 |  | PASS | step 1: test_data/TD-TC-025361.step1.return.json; step 2: test_data/TD-TC-025361.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025362 |  | PASS | step 1: test_data/TD-TC-025362.step1.return.json; step 2: test_data/TD-TC-025362.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025363 |  | PASS | step 1: test_data/TD-TC-025363.step1.return.json; step 2: test_data/TD-TC-025363.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-025364 |  | PASS | test_data/TD-TC-025364.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-025375 |  | PASS | test_data/TD-TC-025375.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-025376 |  | PASS | step 1: test_data/TD-TC-025376.step1.return.json; step 2: test_data/TD-TC-025376.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-025377 |  | PASS | step 1: test_data/TD-TC-025377.step1.return.json; step 2: test_data/TD-TC-025377.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-025378 |  | PASS | step 1: test_data/TD-TC-025378.step1.return.json; step 2: test_data/TD-TC-025378.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-025379 |  | PASS | test_data/TD-TC-025379.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACT | business_scenario | request | TC-025342 |  | PASS | test_data/TD-TC-025342.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACT | business_scenario | request | TC-025343 |  | PASS | step 1: test_data/TD-TC-025343.step1.return.json; step 2: test_data/TD-TC-025343.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACT | business_scenario | request | TC-025344 |  | PASS | step 1: test_data/TD-TC-025344.step1.return.json; step 2: test_data/TD-TC-025344.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACT | business_scenario | request | TC-025345 |  | PASS | step 1: test_data/TD-TC-025345.step1.return.json; step 2: test_data/TD-TC-025345.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACT | business_scenario | request | TC-025346 |  | PASS | test_data/TD-TC-025346.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACT | business_scenario | request | TC-025348 |  | PASS | step 1: test_data/TD-TC-025348.step1.return.json; step 2: test_data/TD-TC-025348.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACT | business_scenario | request | TC-025382 |  | PASS | test_data/TD-TC-025382.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACT | business_scenario | request | TC-025386 |  | PASS | test_data/TD-TC-025386.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACT | business_scenario | request | TC-025389 |  | PASS | test_data/TD-TC-025389.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request | TC-025385 |  | PASS | test_data/TD-TC-025385.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-025349 |  | PASS | test_data/TD-TC-025349.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-025350 |  | PASS | step 1: test_data/TD-TC-025350.step1.return.json; step 2: test_data/TD-TC-025350.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-025351 |  | PASS | step 1: test_data/TD-TC-025351.step1.return.json; step 2: test_data/TD-TC-025351.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-025352 |  | PASS | step 1: test_data/TD-TC-025352.step1.return.json; step 2: test_data/TD-TC-025352.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-025353 |  | PASS | test_data/TD-TC-025353.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_FALLBACK | business_scenario | request | TC-025370 |  | PASS | test_data/TD-TC-025370.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_FALLBACK | business_scenario | request | TC-025371 |  | PASS | step 1: test_data/TD-TC-025371.step1.return.json; step 2: test_data/TD-TC-025371.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_FALLBACK | business_scenario | request | TC-025372 |  | PASS | step 1: test_data/TD-TC-025372.step1.return.json; step 2: test_data/TD-TC-025372.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_FALLBACK | business_scenario | request | TC-025373 |  | PASS | step 1: test_data/TD-TC-025373.step1.return.json; step 2: test_data/TD-TC-025373.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_FALLBACK | business_scenario | request | TC-025374 |  | PASS | test_data/TD-TC-025374.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-MAGSTRIPE | business_scenario | request | TC-025355 |  | PASS | test_data/TD-TC-025355.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-MAGSTRIPE | business_scenario | request | TC-025356 |  | PASS | step 1: test_data/TD-TC-025356.step1.return.json; step 2: test_data/TD-TC-025356.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-MAGSTRIPE | business_scenario | request | TC-025357 |  | PASS | step 1: test_data/TD-TC-025357.step1.return.json; step 2: test_data/TD-TC-025357.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-MAGSTRIPE | business_scenario | request | TC-025358 |  | PASS | step 1: test_data/TD-TC-025358.step1.return.json; step 2: test_data/TD-TC-025358.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-MANUAL | business_scenario | request | TC-025365 |  | PASS | test_data/TD-TC-025365.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-MANUAL | business_scenario | request | TC-025366 |  | PASS | step 1: test_data/TD-TC-025366.step1.return.json; step 2: test_data/TD-TC-025366.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-MANUAL | business_scenario | request | TC-025367 |  | PASS | step 1: test_data/TD-TC-025367.step1.return.json; step 2: test_data/TD-TC-025367.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-MANUAL | business_scenario | request | TC-025368 |  | PASS | step 1: test_data/TD-TC-025368.step1.return.json; step 2: test_data/TD-TC-025368.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-MANUAL | business_scenario | request | TC-025369 |  | PASS | test_data/TD-TC-025369.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-7AD07D29 | BUYPASS ATL105 Voyager Fleet | TS-ATL105-FLEET-VOYAGER-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-7AD07D29 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Voyager Fleet
Segment `UNMAPPED` · Source page 513 · Derivation `business_requirement`

- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025208** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe — TC-025208 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025208.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025210** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe — TC-025210 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025210.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025211** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe — TC-025211 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025211.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025212** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe — TC-025212 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025212.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025213** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe — TC-025213 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025213.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025215** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe — TC-025215 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025215.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025216** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe — TC-025216 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025216.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025221** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe — TC-025221 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025221.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025222** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe — TC-025222 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025222.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025223** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe — TC-025223 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025223.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025224** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe — TC-025224 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025224.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025227** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe — TC-025227 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025227.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025227.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025227.step2.completion.json`
  - **TC-025228** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe — TC-025228 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025228.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025228.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025228.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-025228.step3.reversal.json`
  - **TC-025229** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe — TC-025229 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025229.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025229.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025229.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025229.step3.timeout-reversal.json`
  - **TC-025230** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe — TC-025230 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025230.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025230.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025230.step2.completion.json`
  - **TC-025231** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe — TC-025231 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025231.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025231.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025231.step2.completion.json`
  - **TC-025232** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe — TC-025232 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025232.step1.auth-only.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025232.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-025232.step2.split-tender.json`
  - **TC-025233** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe — TC-025233 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025233.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025233.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025233.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025233.step3.totals.json`
  - **TC-025234** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe — TC-025234 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025234.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025234.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025234.step2.totals.json`
  - **TC-025236** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe — TC-025236 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025236.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025236.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025236.step2.completion.json`
  - **TC-025237** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe — TC-025237 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025237.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025238** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe — TC-025238 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025238.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025240** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe — TC-025240 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025240.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025308** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025308 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025308.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025310** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025310 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025310.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025311** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025311 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025311.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025312** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025312 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025312.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025313** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025313 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025313.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025315** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025315 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025315.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025316** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025316 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025316.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025321** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025321 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025321.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025322** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025322 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025322.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025323** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025323 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025323.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025324** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025324 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025324.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025327** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025327 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025327.json` — 6 segments, 51 elements (24 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025328** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025328 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025328.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025328.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025328.step2.completion.json`
  - **TC-025329** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025329 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025329.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025329.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025329.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-025329.step3.reversal.json`
  - **TC-025330** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025330 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025330.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025330.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025330.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025330.step3.timeout-reversal.json`
  - **TC-025331** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025331 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025331.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025331.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025331.step2.completion.json`
  - **TC-025332** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025332 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025332.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025332.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025332.step2.completion.json`
  - **TC-025333** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025333 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025333.step1.auth-only.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025333.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-025333.step2.split-tender.json`
  - **TC-025334** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025334 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025334.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025334.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025334.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025334.step3.totals.json`
  - **TC-025335** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025335 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025335.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025335.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025335.step2.totals.json`
  - **TC-025337** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025337 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025337.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025337.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025337.step2.completion.json`
  - **TC-025338** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025338 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025338.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025339** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025339 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025339.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025341** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device — TC-025341 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025341.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025094** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025094 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025094.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025096** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025096 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025096.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025097** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025097 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025097.json` — 6 segments, 64 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025098** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025098 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025098.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025099** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025099 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025099.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025101** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025101 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025101.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025102** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025102 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025102.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025107** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025107 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025107.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025108** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025108 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025108.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025109** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025109 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025109.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025110** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025110 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025110.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025111** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025111 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025111.json` — 6 segments, 64 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025112** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025112 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025112.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025116** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025116 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025116.json` — 6 segments, 64 elements (29 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025117** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025117 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025117.json` — 6 segments, 61 elements (26 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025118** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025118 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025118.step1.auth-only.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025118.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025118.step2.completion.json`
  - **TC-025119** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025119 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025119.step1.auth-only.json` — 6 segments, 159 elements (68 provisional, 43 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025119.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025119.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-025119.step3.reversal.json`
  - **TC-025120** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025120 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025120.step1.auth-only.json` — 6 segments, 159 elements (68 provisional, 43 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025120.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025120.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025120.step3.timeout-reversal.json`
  - **TC-025121** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025121 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025121.step1.auth-only.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025121.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025121.step2.completion.json`
  - **TC-025122** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025122 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025122.step1.auth-only.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025122.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025122.step2.completion.json`
  - **TC-025123** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025123 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025123.step1.auth-only.json` — 6 segments, 121 elements (55 provisional, 30 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025123.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-025123.step2.split-tender.json`
  - **TC-025124** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025124 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025124.step1.auth-only.json` — 6 segments, 113 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025124.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025124.step2.completion.json`
  - **TC-025125** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025125 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025125.step1.auth-only.json` — 6 segments, 113 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025125.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025125.step2.completion.json`
  - **TC-025126** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025126 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025126.step1.auth-only.json` — 7 segments, 127 elements (56 provisional, 32 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025126.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025126.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025126.step3.totals.json`
  - **TC-025127** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025127 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025127.step1.auth-only.json` — 7 segments, 78 elements (31 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025127.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025127.step2.totals.json`
  - **TC-025129** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025129 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025129.step1.auth-only.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025129.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025129.step2.completion.json`
  - **TC-025131** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025131 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025131.json` — 6 segments, 64 elements (29 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025133** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025133 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025133.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025134** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025134 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025134.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025135** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025135 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025135.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025136** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025136 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025136.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025137** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025137 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025137.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025138** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025138 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025138.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025381** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip — TC-025381 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025381.json` — 6 segments, 54 elements (25 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025139** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip — TC-025139 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025139.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025141** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip — TC-025141 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025141.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025142** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip — TC-025142 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025142.json` — 6 segments, 64 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025143** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip — TC-025143 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025143.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025144** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip — TC-025144 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025144.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025146** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip — TC-025146 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025146.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025147** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip — TC-025147 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025147.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025152** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip — TC-025152 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025152.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025153** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip — TC-025153 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025153.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025154** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip — TC-025154 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025154.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025155** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip — TC-025155 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025155.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025159** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip — TC-025159 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025159.step1.auth-only.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025159.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025159.step2.completion.json`
  - **TC-025160** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip — TC-025160 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025160.step1.auth-only.json` — 6 segments, 159 elements (68 provisional, 43 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025160.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025160.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-025160.step3.reversal.json`
  - **TC-025161** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip — TC-025161 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025161.step1.auth-only.json` — 6 segments, 159 elements (68 provisional, 43 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025161.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025161.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025161.step3.timeout-reversal.json`
  - **TC-025162** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip — TC-025162 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025162.step1.auth-only.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025162.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025162.step2.completion.json`
  - **TC-025163** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip — TC-025163 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025163.step1.auth-only.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025163.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025163.step2.completion.json`
  - **TC-025164** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip — TC-025164 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025164.step1.auth-only.json` — 6 segments, 121 elements (55 provisional, 30 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025164.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-025164.step2.split-tender.json`
  - **TC-025165** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip — TC-025165 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025165.step1.auth-only.json` — 6 segments, 113 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025165.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025165.step2.completion.json`
  - **TC-025166** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip — TC-025166 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025166.step1.auth-only.json` — 6 segments, 113 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025166.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025166.step2.completion.json`
  - **TC-025167** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip — TC-025167 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025167.step1.auth-only.json` — 7 segments, 127 elements (56 provisional, 32 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025167.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025167.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025167.step3.totals.json`
  - **TC-025168** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip — TC-025168 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025168.step1.auth-only.json` — 7 segments, 78 elements (31 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025168.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025168.step2.totals.json`
  - **TC-025170** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip — TC-025170 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025170.step1.auth-only.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025170.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025170.step2.completion.json`
  - **TC-025172** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip — TC-025172 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025172.json` — 6 segments, 64 elements (29 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025174** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip — TC-025174 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025174.json` — 6 segments, 64 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025380** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip — TC-025380 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025380.json` — 6 segments, 54 elements (25 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025275** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback — TC-025275 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025275.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025277** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback — TC-025277 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025277.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025278** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback — TC-025278 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025278.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025279** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback — TC-025279 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025279.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025280** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback — TC-025280 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025280.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025282** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback — TC-025282 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025282.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025283** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback — TC-025283 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025283.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025288** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback — TC-025288 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025288.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025289** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback — TC-025289 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025289.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025290** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback — TC-025290 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025290.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025291** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback — TC-025291 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025291.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025294** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback — TC-025294 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025294.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025294.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025294.step2.completion.json`
  - **TC-025295** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback — TC-025295 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025295.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025295.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025295.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-025295.step3.reversal.json`
  - **TC-025296** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback — TC-025296 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025296.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025296.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025296.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025296.step3.timeout-reversal.json`
  - **TC-025297** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback — TC-025297 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025297.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025297.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025297.step2.completion.json`
  - **TC-025298** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback — TC-025298 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025298.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025298.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025298.step2.completion.json`
  - **TC-025299** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback — TC-025299 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025299.step1.auth-only.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025299.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-025299.step2.split-tender.json`
  - **TC-025300** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback — TC-025300 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025300.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025300.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025300.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025300.step3.totals.json`
  - **TC-025301** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback — TC-025301 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025301.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025301.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025301.step2.totals.json`
  - **TC-025303** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback — TC-025303 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025303.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025303.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025303.step2.completion.json`
  - **TC-025304** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback — TC-025304 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025304.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025305** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback — TC-025305 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025305.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025307** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback — TC-025307 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025307.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025175** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe — TC-025175 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025175.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025177** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe — TC-025177 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025177.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025178** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe — TC-025178 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025178.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025179** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe — TC-025179 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025179.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025180** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe — TC-025180 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025180.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025182** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe — TC-025182 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025182.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025183** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe — TC-025183 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025183.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025188** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe — TC-025188 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025188.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025189** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe — TC-025189 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025189.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025190** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe — TC-025190 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025190.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025191** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe — TC-025191 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025191.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025194** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe — TC-025194 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025194.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025194.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025194.step2.completion.json`
  - **TC-025195** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe — TC-025195 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025195.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025195.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025195.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-025195.step3.reversal.json`
  - **TC-025196** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe — TC-025196 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025196.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025196.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025196.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025196.step3.timeout-reversal.json`
  - **TC-025197** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe — TC-025197 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025197.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025197.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025197.step2.completion.json`
  - **TC-025198** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe — TC-025198 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025198.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025198.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025198.step2.completion.json`
  - **TC-025199** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe — TC-025199 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025199.step1.auth-only.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025199.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-025199.step2.split-tender.json`
  - **TC-025200** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe — TC-025200 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025200.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025200.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025200.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025200.step3.totals.json`
  - **TC-025201** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe — TC-025201 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025201.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025201.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025201.step2.totals.json`
  - **TC-025203** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe — TC-025203 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025203.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025203.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025203.step2.completion.json`
  - **TC-025205** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe — TC-025205 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025205.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025207** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe — TC-025207 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025207.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025241** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed — TC-025241 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025241.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025243** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed — TC-025243 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025243.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025244** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed — TC-025244 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025244.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025245** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed — TC-025245 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025245.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025246** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed — TC-025246 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025246.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025248** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed — TC-025248 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025248.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025249** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed — TC-025249 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025249.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025254** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed — TC-025254 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025254.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025255** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed — TC-025255 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025255.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025256** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed — TC-025256 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025256.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025257** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed — TC-025257 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025257.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025260** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed — TC-025260 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025260.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025261** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed — TC-025261 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025261.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025261.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025261.step2.completion.json`
  - **TC-025262** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed — TC-025262 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025262.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025262.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025262.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-025262.step3.reversal.json`
  - **TC-025263** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed — TC-025263 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025263.step1.auth-only.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025263.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025263.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025263.step3.timeout-reversal.json`
  - **TC-025264** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed — TC-025264 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025264.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025264.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025264.step2.completion.json`
  - **TC-025265** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed — TC-025265 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025265.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025265.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025265.step2.completion.json`
  - **TC-025266** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed — TC-025266 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025266.step1.auth-only.json` — 5 segments, 97 elements (45 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025266.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-025266.step2.split-tender.json`
  - **TC-025267** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed — TC-025267 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025267.step1.auth-only.json` — 6 segments, 115 elements (51 provisional, 31 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025267.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025267.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025267.step3.totals.json`
  - **TC-025268** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed — TC-025268 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025268.step1.auth-only.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025268.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025268.step2.totals.json`
  - **TC-025270** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed — TC-025270 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025270.step1.auth-only.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-025270.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-025270.step2.completion.json`
  - **TC-025271** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed — TC-025271 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025271.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025272** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed — TC-025272 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025272.json` — 5 segments, 52 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025274** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed — TC-025274 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025274.json` — 5 segments, 52 elements (25 provisional, 16 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025048** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025048 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025048.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025050** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025050 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025050.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025050.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025050.step2.reversal.json`
  - **TC-025051** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025051 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025051.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025051.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025051.step2.timeout-reversal.json`
  - **TC-025052** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025052 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025052.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025052.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025052.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-025052.step3.purchase.json`
  - **TC-025053** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025053 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025053.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025053.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025053.step2.timeout-reversal.json`
  - **TC-025054** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025054 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025054.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025054.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025054.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025054.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025054.step4.timeout-reversal.json`
  - **TC-025055** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025055 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025055.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025055.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025055.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025055.step3.totals.json`
  - **TC-025056** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025056 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025056.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025056.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025056.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025056.step3.totals.json`
  - **TC-025057** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025057 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025057.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025057.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025057.step2.totals.json`
  - **TC-025059** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-025059 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025059.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025083** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025083 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025083.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025085** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025085 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025085.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025085.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025085.step2.reversal.json`
  - **TC-025086** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025086 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025086.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025086.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025086.step2.timeout-reversal.json`
  - **TC-025087** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025087 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025087.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025087.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025087.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-025087.step3.purchase.json`
  - **TC-025088** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025088 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025088.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025088.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025088.step2.timeout-reversal.json`
  - **TC-025089** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025089 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025089.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025089.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025089.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025089.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025089.step4.timeout-reversal.json`
  - **TC-025090** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025090 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025090.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025090.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025090.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025090.step3.totals.json`
  - **TC-025091** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025091 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025091.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025091.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025091.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025091.step3.totals.json`
  - **TC-025092** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025092 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025092.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025092.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025092.step2.totals.json`
  - **TC-025093** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-025093 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025093.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025009** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip — TC-025009 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025009.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025012** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip — TC-025012 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025012.step1.purchase.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025012.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025012.step2.reversal.json`
  - **TC-025013** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip — TC-025013 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025013.step1.purchase.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025013.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025013.step2.timeout-reversal.json`
  - **TC-025014** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip — TC-025014 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025014.step1.purchase.json` — 6 segments, 171 elements (73 provisional, 44 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025014.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025014.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-025014.step3.purchase.json`
  - **TC-025015** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip — TC-025015 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025015.step1.purchase.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025015.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025015.step2.timeout-reversal.json`
  - **TC-025016** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip — TC-025016 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025016.step1.purchase.json` — 6 segments, 208 elements (89 provisional, 57 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025016.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025016.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025016.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025016.step4.timeout-reversal.json`
  - **TC-025017** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip — TC-025017 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025017.step1.purchase.json` — 7 segments, 124 elements (52 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025017.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025017.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025017.step3.totals.json`
  - **TC-025018** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip — TC-025018 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025018.step1.purchase.json` — 7 segments, 124 elements (52 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025018.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025018.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025018.step3.totals.json`
  - **TC-025019** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip — TC-025019 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025019.step1.purchase.json` — 7 segments, 78 elements (31 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025019.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025019.step2.totals.json`
  - **TC-025020** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip — TC-025020 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025020.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025388** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip — TC-025388 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025388.json` — 5 segments, 52 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025384** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip — TC-025384 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025384.json` — 6 segments, 54 elements (24 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0060` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
  - **TC-025390** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip — TC-025390 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025390.json` — 7 segments, 57 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0060` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025023** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip — TC-025023 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025023.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025025** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip — TC-025025 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025025.step1.purchase.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025025.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025025.step2.reversal.json`
  - **TC-025026** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip — TC-025026 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025026.step1.purchase.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025026.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025026.step2.timeout-reversal.json`
  - **TC-025027** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip — TC-025027 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025027.step1.purchase.json` — 6 segments, 171 elements (73 provisional, 44 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025027.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025027.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-025027.step3.purchase.json`
  - **TC-025028** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip — TC-025028 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025028.step1.purchase.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025028.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025028.step2.timeout-reversal.json`
  - **TC-025029** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip — TC-025029 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025029.step1.purchase.json` — 6 segments, 208 elements (89 provisional, 57 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025029.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025029.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025029.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025029.step4.timeout-reversal.json`
  - **TC-025030** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip — TC-025030 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025030.step1.purchase.json` — 7 segments, 124 elements (52 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025030.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025030.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025030.step3.totals.json`
  - **TC-025031** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip — TC-025031 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025031.step1.purchase.json` — 7 segments, 124 elements (52 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025031.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025031.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025031.step3.totals.json`
  - **TC-025032** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip — TC-025032 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025032.step1.purchase.json` — 7 segments, 78 elements (31 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025032.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025032.step2.totals.json`
  - **TC-025033** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip — TC-025033 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025033.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025387** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip — TC-025387 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025387.json` — 6 segments, 54 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0060` (spec_derived, pNone); `100.SegmentLength = 137` (spec_derived, pNone)
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025383** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip — TC-025383 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025383.json` — 6 segments, 54 elements (24 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0060` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025072** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback — TC-025072 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025072.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025074** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback — TC-025074 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025074.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025074.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025074.step2.reversal.json`
  - **TC-025075** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback — TC-025075 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025075.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025075.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025075.step2.timeout-reversal.json`
  - **TC-025076** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback — TC-025076 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025076.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025076.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025076.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-025076.step3.purchase.json`
  - **TC-025077** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback — TC-025077 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025077.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025077.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025077.step2.timeout-reversal.json`
  - **TC-025078** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback — TC-025078 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025078.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025078.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025078.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025078.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025078.step4.timeout-reversal.json`
  - **TC-025079** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback — TC-025079 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025079.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025079.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025079.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025079.step3.totals.json`
  - **TC-025080** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback — TC-025080 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025080.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025080.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025080.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025080.step3.totals.json`
  - **TC-025081** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback — TC-025081 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025081.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025081.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025081.step2.totals.json`
  - **TC-025082** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback — TC-025082 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025082.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025036** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe — TC-025036 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025036.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025039** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe — TC-025039 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025039.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025039.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025039.step2.reversal.json`
  - **TC-025040** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe — TC-025040 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025040.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025040.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025040.step2.timeout-reversal.json`
  - **TC-025041** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe — TC-025041 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025041.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025041.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025041.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-025041.step3.purchase.json`
  - **TC-025042** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe — TC-025042 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025042.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025042.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025042.step2.timeout-reversal.json`
  - **TC-025043** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe — TC-025043 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025043.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025043.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025043.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025043.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025043.step4.timeout-reversal.json`
  - **TC-025044** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe — TC-025044 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025044.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025044.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025044.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025044.step3.totals.json`
  - **TC-025045** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe — TC-025045 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025045.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025045.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025045.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025045.step3.totals.json`
  - **TC-025046** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe — TC-025046 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025046.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025046.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025046.step2.totals.json`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025060** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed — TC-025060 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025060.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025063** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed — TC-025063 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025063.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025063.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025063.step2.reversal.json`
  - **TC-025064** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed — TC-025064 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025064.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025064.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025064.step2.timeout-reversal.json`
  - **TC-025065** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed — TC-025065 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025065.step1.purchase.json` — 5 segments, 147 elements (63 provisional, 42 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025065.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025065.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-025065.step3.purchase.json`
  - **TC-025066** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed — TC-025066 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025066.step1.purchase.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025066.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025066.step2.timeout-reversal.json`
  - **TC-025067** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed — TC-025067 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025067.step1.purchase.json` — 5 segments, 196 elements (84 provisional, 56 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025067.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025067.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025067.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025067.step4.timeout-reversal.json`
  - **TC-025068** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed — TC-025068 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025068.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025068.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025068.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025068.step3.totals.json`
  - **TC-025069** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed — TC-025069 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025069.step1.purchase.json` — 6 segments, 112 elements (47 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025069.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-025069.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-025069.step3.totals.json`
  - **TC-025070** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed — TC-025070 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025070.step1.purchase.json` — 6 segments, 66 elements (26 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-025070.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025070.step2.totals.json`
  - **TC-025071** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed — TC-025071 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025071.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025360** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe — TC-025360 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025360.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025361** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe — TC-025361 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025361.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025361.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025361.step2.reversal.json`
  - **TC-025362** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe — TC-025362 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025362.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025362.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025362.step2.reversal.json`
  - **TC-025363** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe — TC-025363 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025363.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025363.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025363.step2.totals.json`
  - **TC-025364** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe — TC-025364 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025364.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025375** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-025375 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025375.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025376** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-025376 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025376.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025376.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025376.step2.reversal.json`
  - **TC-025377** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-025377 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025377.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025377.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025377.step2.reversal.json`
  - **TC-025378** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-025378 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025378.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025378.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025378.step2.totals.json`
  - **TC-025379** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-025379 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025379.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACT** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025342** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip — TC-025342 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025342.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025343** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip — TC-025343 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025343.step1.return.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025343.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025343.step2.reversal.json`
  - **TC-025344** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip — TC-025344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025344.step1.return.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025344.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025344.step2.reversal.json`
  - **TC-025345** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip — TC-025345 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025345.step1.return.json` — 7 segments, 78 elements (35 provisional, 18 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025345.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025345.step2.totals.json`
  - **TC-025346** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip — TC-025346 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025346.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025348** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip — TC-025348 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025348.step1.return.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025348.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-025348.step2.void-return.json`
  - **TC-025382** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip — TC-025382 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025382.json` — 6 segments, 53 elements (24 provisional, 13 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7060` (spec_derived, pNone); `100.SegmentLength = 103` (spec_derived, pNone)
  - **TC-025386** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip — TC-025386 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025386.json` — 6 segments, 54 elements (24 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7060` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
  - **TC-025389** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip — TC-025389 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025389.json` — 6 segments, 55 elements (25 provisional, 14 awaiting client value)
    - Key values: `100.ApprovalNumber = AAAAA#` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7060` (spec_derived, pNone)
- **TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025385** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip — TC-025385 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025385.json` — 7 segments, 55 elements (25 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7060` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
- **TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025349** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip — TC-025349 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025349.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025350** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip — TC-025350 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025350.step1.return.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025350.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025350.step2.reversal.json`
  - **TC-025351** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip — TC-025351 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025351.step1.return.json` — 6 segments, 110 elements (47 provisional, 29 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025351.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025351.step2.reversal.json`
  - **TC-025352** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip — TC-025352 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025352.step1.return.json` — 7 segments, 78 elements (35 provisional, 18 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025352.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025352.step2.totals.json`
  - **TC-025353** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip — TC-025353 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025353.json` — 6 segments, 61 elements (27 provisional, 15 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-EMV_FALLBACK** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025370** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback — TC-025370 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025370.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025371** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback — TC-025371 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025371.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025371.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025371.step2.reversal.json`
  - **TC-025372** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback — TC-025372 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025372.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025372.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025372.step2.reversal.json`
  - **TC-025373** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback — TC-025373 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025373.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025373.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025373.step2.totals.json`
  - **TC-025374** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback — TC-025374 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025374.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-VOYAGER-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-MAGSTRIPE** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025355** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe — TC-025355 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025355.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7060` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-025356** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe — TC-025356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025356.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025356.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025356.step2.reversal.json`
  - **TC-025357** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe — TC-025357 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025357.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025357.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025357.step2.reversal.json`
  - **TC-025358** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe — TC-025358 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025358.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025358.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025358.step2.totals.json`
- **TS-ATL105-FLEET-VOYAGER-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-MANUAL** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-025365** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed — TC-025365 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025365.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-025366** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed — TC-025366 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025366.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025366.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025366.step2.reversal.json`
  - **TC-025367** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed — TC-025367 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025367.step1.return.json` — 5 segments, 98 elements (42 provisional, 28 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025367.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-025367.step2.reversal.json`
  - **TC-025368** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed — TC-025368 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025368.step1.return.json` — 6 segments, 66 elements (30 provisional, 17 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-025368.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-025368.step2.totals.json`
  - **TC-025369** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed — TC-025369 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-025369.json` — 5 segments, 49 elements (22 provisional, 14 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7060` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
- **TS-ATL105-FLEET-VOYAGER-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-VOYAGER-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
