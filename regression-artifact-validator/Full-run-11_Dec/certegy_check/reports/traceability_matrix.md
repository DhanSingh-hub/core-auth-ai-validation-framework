# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-cabb3d4227` · Filter `full-atl105` · Selection `{"network": ["CERTEGY"], "platform": ["BUYPASS"], "program": ["CHECK"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T12:23:07.721841+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T12:23:09.513667+00:00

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
| Total scenarios / test cases | 60 / 107 |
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
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005429 |  | PASS | test_data/TD-TC-005429.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005430 |  | PASS | step 1: test_data/TD-TC-005430.step1.auth-only.json; step 2: test_data/TD-TC-005430.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005431 |  | PASS | step 1: test_data/TD-TC-005431.step1.auth-only.json; step 2: test_data/TD-TC-005431.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005432 |  | PASS | step 1: test_data/TD-TC-005432.step1.auth-only.json; step 2: test_data/TD-TC-005432.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005433 |  | PASS | step 1: test_data/TD-TC-005433.step1.auth-only.json; step 2: test_data/TD-TC-005433.step2.completion.json; step 3: test_data/TD-TC-005433.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005434 |  | PASS | step 1: test_data/TD-TC-005434.step1.auth-only.json; step 2: test_data/TD-TC-005434.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005435 |  | PASS | step 1: test_data/TD-TC-005435.step1.auth-only.json; step 2: test_data/TD-TC-005435.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005436 |  | PASS | test_data/TD-TC-005436.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005445 |  | PASS | test_data/TD-TC-005445.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005446 |  | PASS | step 1: test_data/TD-TC-005446.step1.auth-only.json; step 2: test_data/TD-TC-005446.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005447 |  | PASS | step 1: test_data/TD-TC-005447.step1.auth-only.json; step 2: test_data/TD-TC-005447.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005448 |  | PASS | step 1: test_data/TD-TC-005448.step1.auth-only.json; step 2: test_data/TD-TC-005448.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005449 |  | PASS | step 1: test_data/TD-TC-005449.step1.auth-only.json; step 2: test_data/TD-TC-005449.step2.completion.json; step 3: test_data/TD-TC-005449.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005450 |  | PASS | step 1: test_data/TD-TC-005450.step1.auth-only.json; step 2: test_data/TD-TC-005450.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005451 |  | PASS | step 1: test_data/TD-TC-005451.step1.auth-only.json; step 2: test_data/TD-TC-005451.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-005452 |  | PASS | test_data/TD-TC-005452.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005421 |  | PASS | test_data/TD-TC-005421.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005422 |  | PASS | step 1: test_data/TD-TC-005422.step1.auth-only.json; step 2: test_data/TD-TC-005422.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005423 |  | PASS | step 1: test_data/TD-TC-005423.step1.auth-only.json; step 2: test_data/TD-TC-005423.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005424 |  | PASS | step 1: test_data/TD-TC-005424.step1.auth-only.json; step 2: test_data/TD-TC-005424.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005425 |  | PASS | step 1: test_data/TD-TC-005425.step1.auth-only.json; step 2: test_data/TD-TC-005425.step2.completion.json; step 3: test_data/TD-TC-005425.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005426 |  | PASS | step 1: test_data/TD-TC-005426.step1.auth-only.json; step 2: test_data/TD-TC-005426.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005427 |  | PASS | step 1: test_data/TD-TC-005427.step1.auth-only.json; step 2: test_data/TD-TC-005427.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-005428 |  | PASS | test_data/TD-TC-005428.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MANUAL | business_scenario | request | TC-005437 |  | PASS | test_data/TD-TC-005437.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MANUAL | business_scenario | request | TC-005438 |  | PASS | step 1: test_data/TD-TC-005438.step1.auth-only.json; step 2: test_data/TD-TC-005438.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MANUAL | business_scenario | request | TC-005439 |  | PASS | step 1: test_data/TD-TC-005439.step1.auth-only.json; step 2: test_data/TD-TC-005439.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MANUAL | business_scenario | request | TC-005440 |  | PASS | step 1: test_data/TD-TC-005440.step1.auth-only.json; step 2: test_data/TD-TC-005440.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MANUAL | business_scenario | request | TC-005441 |  | PASS | step 1: test_data/TD-TC-005441.step1.auth-only.json; step 2: test_data/TD-TC-005441.step2.completion.json; step 3: test_data/TD-TC-005441.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MANUAL | business_scenario | request | TC-005442 |  | PASS | step 1: test_data/TD-TC-005442.step1.auth-only.json; step 2: test_data/TD-TC-005442.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MANUAL | business_scenario | request | TC-005443 |  | PASS | step 1: test_data/TD-TC-005443.step1.auth-only.json; step 2: test_data/TD-TC-005443.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MANUAL | business_scenario | request | TC-005444 |  | PASS | test_data/TD-TC-005444.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MANUAL | business_scenario | request | TC-005453 |  | PASS | test_data/TD-TC-005453.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request | TC-005454 |  | PASS | test_data/TD-TC-005454.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005347 |  | PASS | test_data/TD-TC-005347.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005349 |  | PASS | test_data/TD-TC-005349.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005350 |  | PASS | test_data/TD-TC-005350.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005351 |  | PASS | test_data/TD-TC-005351.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005353 |  | PASS | test_data/TD-TC-005353.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005354 |  | PASS | test_data/TD-TC-005354.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005359 |  | PASS | test_data/TD-TC-005359.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005360 |  | PASS | test_data/TD-TC-005360.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005361 |  | PASS | test_data/TD-TC-005361.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005362 |  | PASS | test_data/TD-TC-005362.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005363 |  | PASS | step 1: test_data/TD-TC-005363.step1.purchase.json; step 2: test_data/TD-TC-005363.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005364 |  | PASS | step 1: test_data/TD-TC-005364.step1.purchase.json; step 2: test_data/TD-TC-005364.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005367 |  | PASS | test_data/TD-TC-005367.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005368 |  | PASS | test_data/TD-TC-005368.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-005370 |  | PASS | test_data/TD-TC-005370.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005396 |  | PASS | test_data/TD-TC-005396.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005398 |  | PASS | test_data/TD-TC-005398.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005399 |  | PASS | test_data/TD-TC-005399.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005400 |  | PASS | test_data/TD-TC-005400.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005402 |  | PASS | test_data/TD-TC-005402.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005403 |  | PASS | test_data/TD-TC-005403.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005408 |  | PASS | test_data/TD-TC-005408.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005409 |  | PASS | test_data/TD-TC-005409.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005410 |  | PASS | test_data/TD-TC-005410.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005411 |  | PASS | test_data/TD-TC-005411.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005412 |  | PASS | test_data/TD-TC-005412.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005413 |  | PASS | step 1: test_data/TD-TC-005413.step1.purchase.json; step 2: test_data/TD-TC-005413.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005414 |  | PASS | step 1: test_data/TD-TC-005414.step1.purchase.json; step 2: test_data/TD-TC-005414.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005417 |  | PASS | test_data/TD-TC-005417.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005418 |  | PASS | test_data/TD-TC-005418.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-005420 |  | PASS | test_data/TD-TC-005420.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005312 |  | PASS | test_data/TD-TC-005312.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005314 |  | PASS | test_data/TD-TC-005314.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005315 |  | PASS | test_data/TD-TC-005315.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005316 |  | PASS | test_data/TD-TC-005316.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005318 |  | PASS | test_data/TD-TC-005318.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005319 |  | PASS | test_data/TD-TC-005319.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005324 |  | PASS | test_data/TD-TC-005324.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005325 |  | PASS | test_data/TD-TC-005325.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005326 |  | PASS | test_data/TD-TC-005326.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005327 |  | PASS | test_data/TD-TC-005327.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005328 |  | PASS | test_data/TD-TC-005328.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005329 |  | PASS | test_data/TD-TC-005329.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005330 |  | PASS | test_data/TD-TC-005330.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005331 |  | PASS | step 1: test_data/TD-TC-005331.step1.purchase.json; step 2: test_data/TD-TC-005331.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005332 |  | PASS | step 1: test_data/TD-TC-005332.step1.purchase.json; step 2: test_data/TD-TC-005332.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005335 |  | PASS | test_data/TD-TC-005335.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005336 |  | PASS | test_data/TD-TC-005336.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005338 |  | PASS | test_data/TD-TC-005338.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005339 |  | PASS | test_data/TD-TC-005339.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005340 |  | PASS | test_data/TD-TC-005340.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005341 |  | PASS | test_data/TD-TC-005341.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005342 |  | PASS | test_data/TD-TC-005342.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005343 |  | PASS | test_data/TD-TC-005343.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005344 |  | PASS | test_data/TD-TC-005344.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005345 |  | PASS | test_data/TD-TC-005345.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE | business_scenario | request | TC-005346 |  | PASS | test_data/TD-TC-005346.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL | business_scenario | request | TC-005371 |  | PASS | test_data/TD-TC-005371.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL | business_scenario | request | TC-005373 |  | PASS | test_data/TD-TC-005373.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL | business_scenario | request | TC-005374 |  | PASS | test_data/TD-TC-005374.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL | business_scenario | request | TC-005375 |  | PASS | test_data/TD-TC-005375.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL | business_scenario | request | TC-005377 |  | PASS | test_data/TD-TC-005377.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL | business_scenario | request | TC-005378 |  | PASS | test_data/TD-TC-005378.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL | business_scenario | request | TC-005383 |  | PASS | test_data/TD-TC-005383.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL | business_scenario | request | TC-005384 |  | PASS | test_data/TD-TC-005384.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL | business_scenario | request | TC-005385 |  | PASS | test_data/TD-TC-005385.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL | business_scenario | request | TC-005386 |  | PASS | test_data/TD-TC-005386.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL | business_scenario | request | TC-005387 |  | PASS | test_data/TD-TC-005387.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL | business_scenario | request | TC-005388 |  | PASS | step 1: test_data/TD-TC-005388.step1.purchase.json; step 2: test_data/TD-TC-005388.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL | business_scenario | request | TC-005389 |  | PASS | step 1: test_data/TD-TC-005389.step1.purchase.json; step 2: test_data/TD-TC-005389.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL | business_scenario | request | TC-005392 |  | PASS | test_data/TD-TC-005392.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL | business_scenario | request | TC-005393 |  | PASS | test_data/TD-TC-005393.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL | business_scenario | request | TC-005395 |  | PASS | test_data/TD-TC-005395.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-B179DD13 | BUYPASS ATL105 Certegy Check | TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-B179DD13 — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Certegy Check
Segment `UNMAPPED` · Source page 511 · Derivation `business_requirement`

- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005429** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Magnetic Stripe — TC-005429 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005429.json` — 4 segments, 35 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = KS100363` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3041` (spec_derived, pNone)
  - **TC-005430** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Magnetic Stripe — TC-005430 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005430.step1.auth-only.json` — 4 segments, 70 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = VA040875` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005430.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005430.step2.completion.json`
  - **TC-005431** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Magnetic Stripe — TC-005431 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005431.step1.auth-only.json` — 4 segments, 70 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = XX120689` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005431.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005431.step2.completion.json`
  - **TC-005432** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Magnetic Stripe — TC-005432 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005432.step1.auth-only.json` — 4 segments, 70 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = NS112796` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005432.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005432.step2.completion.json`
  - **TC-005433** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Magnetic Stripe — TC-005433 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005433.step1.auth-only.json` — 5 segments, 87 elements (29 provisional, 7 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = CA101589` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005433.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005433.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005433.step3.totals.json`
  - **TC-005434** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Magnetic Stripe — TC-005434 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005434.step1.auth-only.json` — 5 segments, 52 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = CO022383` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005434.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005434.step2.totals.json`
  - **TC-005435** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Magnetic Stripe — TC-005435 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005435.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005435.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005435.step2.completion.json`
  - **TC-005436** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Magnetic Stripe — TC-005436 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005436.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3041` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005445** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Mobile Commerce Device — TC-005445 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005445.json` — 4 segments, 35 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = PE112601` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3041` (spec_derived, pNone)
  - **TC-005446** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Mobile Commerce Device — TC-005446 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005446.step1.auth-only.json` — 4 segments, 70 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = MN081180` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005446.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005446.step2.completion.json`
  - **TC-005447** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Mobile Commerce Device — TC-005447 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005447.step1.auth-only.json` — 4 segments, 70 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = WV031389` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005447.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005447.step2.completion.json`
  - **TC-005448** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Mobile Commerce Device — TC-005448 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005448.step1.auth-only.json` — 4 segments, 70 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = AP011985` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005448.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005448.step2.completion.json`
  - **TC-005449** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Mobile Commerce Device — TC-005449 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005449.step1.auth-only.json` — 5 segments, 87 elements (29 provisional, 7 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = VA022500` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005449.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005449.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005449.step3.totals.json`
  - **TC-005450** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Mobile Commerce Device — TC-005450 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005450.step1.auth-only.json` — 5 segments, 52 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = HI082471` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005450.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005450.step2.totals.json`
  - **TC-005451** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Mobile Commerce Device — TC-005451 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005451.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005451.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005451.step2.completion.json`
  - **TC-005452** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Mobile Commerce Device — TC-005452 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005452.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3041` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Certegy Check Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Certegy Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005421** — BUYPASS ATL105 Certegy Check Authorization Only – Magnetic Stripe — TC-005421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005421.json` — 4 segments, 35 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = RI062056` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3041` (spec_derived, pNone)
  - **TC-005422** — BUYPASS ATL105 Certegy Check Authorization Only – Magnetic Stripe — TC-005422 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005422.step1.auth-only.json` — 4 segments, 70 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = NM112659` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005422.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005422.step2.completion.json`
  - **TC-005423** — BUYPASS ATL105 Certegy Check Authorization Only – Magnetic Stripe — TC-005423 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005423.step1.auth-only.json` — 4 segments, 70 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = XX091480` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005423.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005423.step2.completion.json`
  - **TC-005424** — BUYPASS ATL105 Certegy Check Authorization Only – Magnetic Stripe — TC-005424 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005424.step1.auth-only.json` — 4 segments, 70 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = ON052058` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005424.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005424.step2.completion.json`
  - **TC-005425** — BUYPASS ATL105 Certegy Check Authorization Only – Magnetic Stripe — TC-005425 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005425.step1.auth-only.json` — 5 segments, 87 elements (29 provisional, 7 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = GU110964` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005425.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005425.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005425.step3.totals.json`
  - **TC-005426** — BUYPASS ATL105 Certegy Check Authorization Only – Magnetic Stripe — TC-005426 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005426.step1.auth-only.json` — 5 segments, 52 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = FL100974` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005426.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005426.step2.totals.json`
  - **TC-005427** — BUYPASS ATL105 Certegy Check Authorization Only – Magnetic Stripe — TC-005427 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005427.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005427.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005427.step2.completion.json`
  - **TC-005428** — BUYPASS ATL105 Certegy Check Authorization Only – Magnetic Stripe — TC-005428 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005428.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3041` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Certegy Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Certegy Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Certegy Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Certegy Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Certegy Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Certegy Check Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MANUAL** — BUYPASS ATL105 Certegy Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005437** — BUYPASS ATL105 Certegy Check Authorization Only – Manual / Keyed — TC-005437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005437.json` — 4 segments, 35 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = WV102393` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3041` (spec_derived, pNone)
  - **TC-005438** — BUYPASS ATL105 Certegy Check Authorization Only – Manual / Keyed — TC-005438 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005438.step1.auth-only.json` — 4 segments, 70 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = PE070695` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005438.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005438.step2.completion.json`
  - **TC-005439** — BUYPASS ATL105 Certegy Check Authorization Only – Manual / Keyed — TC-005439 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005439.step1.auth-only.json` — 4 segments, 70 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = SC121181` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005439.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005439.step2.completion.json`
  - **TC-005440** — BUYPASS ATL105 Certegy Check Authorization Only – Manual / Keyed — TC-005440 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005440.step1.auth-only.json` — 4 segments, 70 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = DC081764` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005440.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005440.step2.completion.json`
  - **TC-005441** — BUYPASS ATL105 Certegy Check Authorization Only – Manual / Keyed — TC-005441 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005441.step1.auth-only.json` — 5 segments, 87 elements (29 provisional, 7 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = VA110859` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005441.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005441.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-005441.step3.totals.json`
  - **TC-005442** — BUYPASS ATL105 Certegy Check Authorization Only – Manual / Keyed — TC-005442 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005442.step1.auth-only.json` — 5 segments, 52 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = RI020401` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005442.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005442.step2.totals.json`
  - **TC-005443** — BUYPASS ATL105 Certegy Check Authorization Only – Manual / Keyed — TC-005443 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005443.step1.auth-only.json` — 4 segments, 70 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 118` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-005443.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-005443.step2.completion.json`
  - **TC-005444** — BUYPASS ATL105 Certegy Check Authorization Only – Manual / Keyed — TC-005444 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005444.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3041` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005453** — BUYPASS ATL105 Certegy Check Authorization Only – Manual / Keyed — TC-005453 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005453.json` — 4 segments, 28 elements (9 provisional, 1 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = OR032566` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3041` (spec_derived, pNone)
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Certegy Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Certegy Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 Certegy Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 Certegy Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Certegy Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005454** — BUYPASS ATL105 Certegy Check Authorization Only – Manual / Keyed — TC-005454 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005454.json` — 5 segments, 37 elements (8 provisional, 1 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = NC010364` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = AAAAA` (deliberate_violation, pNone)
- **TS-ATL105-CHECK-CERTEGY-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Certegy Check Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005347** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe — TC-005347 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005347.json` — 4 segments, 35 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = VT030760` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005349** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe — TC-005349 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005349.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = VT030760` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005350** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe — TC-005350 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005350.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = VT030760` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005351** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe — TC-005351 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005351.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = VT030760` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005353** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe — TC-005353 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005353.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = VT030760` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005354** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe — TC-005354 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005354.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = VT030760` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005359** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe — TC-005359 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005359.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = VT030760` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005360** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe — TC-005360 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005360.json` — 4 segments, 35 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = VT030760` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005361** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe — TC-005361 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005361.json` — 4 segments, 35 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = VT030760` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005362** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe — TC-005362 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005362.json` — 4 segments, 39 elements (13 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = KY050500` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005363** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe — TC-005363 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005363.step1.purchase.json` — 4 segments, 69 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = AL040870` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005363.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-005363.step2.split-tender.json`
  - **TC-005364** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe — TC-005364 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005364.step1.purchase.json` — 5 segments, 52 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = NA122269` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005364.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005364.step2.totals.json`
  - **TC-005367** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe — TC-005367 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005367.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005368** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe — TC-005368 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005368.json` — 4 segments, 38 elements (13 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = VT030760` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005370** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe — TC-005370 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005370.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = VT030760` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005396** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005396 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005396.json` — 4 segments, 35 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = MS032775` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005398** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005398 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005398.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = MS032775` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005399** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005399 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005399.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = MS032775` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005400** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005400 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005400.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = MS032775` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005402** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005402 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005402.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = MS032775` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005403** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005403.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = MS032775` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005408** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005408 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005408.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = MS032775` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005409** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005409 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005409.json` — 4 segments, 35 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = MS032775` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005410** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005410 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005410.json` — 4 segments, 35 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = MS032775` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005411** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005411 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005411.json` — 4 segments, 39 elements (13 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = OK101369` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005412** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005412 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005412.json` — 5 segments, 37 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = MS032775` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005413** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005413 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005413.step1.purchase.json` — 4 segments, 69 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = NJ050757` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005413.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-005413.step2.split-tender.json`
  - **TC-005414** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005414 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005414.step1.purchase.json` — 5 segments, 52 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = FL022378` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005414.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005414.step2.totals.json`
  - **TC-005417** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005417 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005417.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005418** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005418 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005418.json` — 4 segments, 38 elements (13 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = MS032775` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005420** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device — TC-005420 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005420.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = MS032775` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Certegy Check Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005312** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005312 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005312.json` — 4 segments, 35 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = RI072760` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005314** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005314 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005314.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = RI072760` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005315** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005315 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005315.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = RI072760` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005316** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005316 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005316.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = RI072760` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005318** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005318 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005318.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = RI072760` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005319** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005319 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005319.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = RI072760` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005324** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005324 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005324.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = RI072760` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005325** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005325 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005325.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = RI072760` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005326** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005326 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005326.json` — 4 segments, 35 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = RI072760` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005327** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005327 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005327.json` — 4 segments, 35 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = RI072760` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005328** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005328 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005328.json` — 4 segments, 39 elements (13 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = DE111479` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005329** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005329 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005329.json` — 4 segments, 38 elements (13 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = RI072760` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005330** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005330 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005330.json` — 4 segments, 35 elements (10 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = RI072760` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005331** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005331 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005331.step1.purchase.json` — 4 segments, 69 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = GU122481` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005331.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-005331.step2.split-tender.json`
  - **TC-005332** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005332 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005332.step1.purchase.json` — 5 segments, 52 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = NC042383` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005332.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005332.step2.totals.json`
  - **TC-005335** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005335 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005335.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005336** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005336 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005336.json` — 4 segments, 38 elements (13 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = RI072760` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005338** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005338 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005338.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = RI072760` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005339** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005339 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005339.json` — 4 segments, 35 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = SC041570` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6041` (spec_derived, pNone)
  - **TC-005340** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005340 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005340.json` — 4 segments, 35 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = DE080898` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B041` (spec_derived, pNone)
  - **TC-005341** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005341 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005341.json` — 4 segments, 35 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = AE092493` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7041` (spec_derived, pNone)
  - **TC-005342** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005342 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005342.json` — 4 segments, 35 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 8041` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005343** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005343 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005343.json` — 4 segments, 35 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = Z041` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005344** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005344.json` — 4 segments, 35 elements (13 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S041` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-005345** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005345 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005345.json` — 4 segments, 35 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = CO030793` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E041` (spec_derived, pNone)
  - **TC-005346** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe — TC-005346 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005346.json` — 4 segments, 35 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = TN081563` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A041` (spec_derived, pNone)
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Certegy Check Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL** — BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-005371** — BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed — TC-005371 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005371.json` — 4 segments, 35 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = NA100382` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005373** — BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed — TC-005373 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005373.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = NA100382` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005374** — BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed — TC-005374 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005374.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = NA100382` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005375** — BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed — TC-005375 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005375.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = NA100382` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005377** — BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed — TC-005377 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005377.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = NA100382` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005378** — BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed — TC-005378 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005378.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = NA100382` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005383** — BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed — TC-005383 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005383.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = NA100382` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005384** — BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed — TC-005384 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005384.json` — 4 segments, 35 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = NA100382` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005385** — BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed — TC-005385 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005385.json` — 4 segments, 35 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = NA100382` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005386** — BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed — TC-005386 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005386.json` — 4 segments, 39 elements (13 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = NV041080` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005387** — BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed — TC-005387 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005387.json` — 4 segments, 35 elements (11 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = NA100382` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005388** — BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed — TC-005388 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005388.step1.purchase.json` — 4 segments, 69 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = MO041272` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005388.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-005388.step2.split-tender.json`
  - **TC-005389** — BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed — TC-005389 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005389.step1.purchase.json` — 5 segments, 52 elements (15 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = VA111601` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 122` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-005389.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-005389.step2.totals.json`
  - **TC-005392** — BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed — TC-005392 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005392.json` — 4 segments, 35 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone); `100.SegmentLength = 118` (spec_derived, pNone)
  - **TC-005393** — BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed — TC-005393 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005393.json` — 4 segments, 38 elements (13 provisional, 2 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = NA100382` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
  - **TC-005395** — BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed — TC-005395 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-005395.json` — 4 segments, 38 elements (14 provisional, 4 awaiting client value)
    - Key values: `100.CardDiscretionaryBlockData = NA100382` (spec_derived, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0041` (spec_derived, pNone)
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-CHECK-CERTEGY-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 Certegy Check Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
