# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-ec9069a63e` · Filter `full-atl105` · Selection `{"network": ["MASTERCARD"], "platform": ["BUYPASS"], "program": ["FLEET"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T11:59:13.002933+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T11:59:15.348768+00:00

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
| Total scenarios / test cases | 219 / 416 |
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
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002517 |  | PASS | test_data/TD-TC-002517.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002518 |  | PASS | test_data/TD-TC-002518.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002519 |  | PASS | step 1: test_data/TD-TC-002519.step1.auth-only.json; step 2: test_data/TD-TC-002519.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002520 |  | PASS | step 1: test_data/TD-TC-002520.step1.auth-only.json; step 2: test_data/TD-TC-002520.step2.completion.json; step 3: test_data/TD-TC-002520.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002521 |  | PASS | step 1: test_data/TD-TC-002521.step1.auth-only.json; step 2: test_data/TD-TC-002521.step2.completion.json; step 3: test_data/TD-TC-002521.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002522 |  | PASS | step 1: test_data/TD-TC-002522.step1.auth-only.json; step 2: test_data/TD-TC-002522.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002523 |  | PASS | step 1: test_data/TD-TC-002523.step1.auth-only.json; step 2: test_data/TD-TC-002523.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002524 |  | PASS | step 1: test_data/TD-TC-002524.step1.auth-only.json; step 2: test_data/TD-TC-002524.step2.completion.json; step 3: test_data/TD-TC-002524.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002525 |  | PASS | step 1: test_data/TD-TC-002525.step1.auth-only.json; step 2: test_data/TD-TC-002525.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002526 |  | PASS | step 1: test_data/TD-TC-002526.step1.auth-only.json; step 2: test_data/TD-TC-002526.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002527 |  | PASS | test_data/TD-TC-002527.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002668 |  | PASS | test_data/TD-TC-002668.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002669 |  | PASS | test_data/TD-TC-002669.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002670 |  | PASS | step 1: test_data/TD-TC-002670.step1.auth-only.json; step 2: test_data/TD-TC-002670.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002671 |  | PASS | step 1: test_data/TD-TC-002671.step1.auth-only.json; step 2: test_data/TD-TC-002671.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002672 |  | PASS | step 1: test_data/TD-TC-002672.step1.auth-only.json; step 2: test_data/TD-TC-002672.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-002551 |  | PASS | test_data/TD-TC-002551.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-002552 |  | PASS | test_data/TD-TC-002552.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-002553 |  | PASS | step 1: test_data/TD-TC-002553.step1.auth-only.json; step 2: test_data/TD-TC-002553.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-002554 |  | PASS | step 1: test_data/TD-TC-002554.step1.auth-only.json; step 2: test_data/TD-TC-002554.step2.completion.json; step 3: test_data/TD-TC-002554.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-002555 |  | PASS | step 1: test_data/TD-TC-002555.step1.auth-only.json; step 2: test_data/TD-TC-002555.step2.completion.json; step 3: test_data/TD-TC-002555.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-002556 |  | PASS | step 1: test_data/TD-TC-002556.step1.auth-only.json; step 2: test_data/TD-TC-002556.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-002557 |  | PASS | step 1: test_data/TD-TC-002557.step1.auth-only.json; step 2: test_data/TD-TC-002557.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-002558 |  | PASS | step 1: test_data/TD-TC-002558.step1.auth-only.json; step 2: test_data/TD-TC-002558.step2.completion.json; step 3: test_data/TD-TC-002558.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-002559 |  | PASS | step 1: test_data/TD-TC-002559.step1.auth-only.json; step 2: test_data/TD-TC-002559.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-002560 |  | PASS | step 1: test_data/TD-TC-002560.step1.auth-only.json; step 2: test_data/TD-TC-002560.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-002561 |  | PASS | test_data/TD-TC-002561.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002673 |  | PASS | test_data/TD-TC-002673.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002674 |  | PASS | test_data/TD-TC-002674.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002675 |  | PASS | step 1: test_data/TD-TC-002675.step1.auth-only.json; step 2: test_data/TD-TC-002675.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002676 |  | PASS | step 1: test_data/TD-TC-002676.step1.auth-only.json; step 2: test_data/TD-TC-002676.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002677 |  | PASS | step 1: test_data/TD-TC-002677.step1.auth-only.json; step 2: test_data/TD-TC-002677.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-002476 |  | PASS | test_data/TD-TC-002476.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-002477 |  | PASS | test_data/TD-TC-002477.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-002478 |  | PASS | step 1: test_data/TD-TC-002478.step1.auth-only.json; step 2: test_data/TD-TC-002478.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-002479 |  | PASS | step 1: test_data/TD-TC-002479.step1.auth-only.json; step 2: test_data/TD-TC-002479.step2.completion.json; step 3: test_data/TD-TC-002479.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-002480 |  | PASS | step 1: test_data/TD-TC-002480.step1.auth-only.json; step 2: test_data/TD-TC-002480.step2.completion.json; step 3: test_data/TD-TC-002480.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-002481 |  | PASS | step 1: test_data/TD-TC-002481.step1.auth-only.json; step 2: test_data/TD-TC-002481.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-002482 |  | PASS | step 1: test_data/TD-TC-002482.step1.auth-only.json; step 2: test_data/TD-TC-002482.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-002483 |  | PASS | step 1: test_data/TD-TC-002483.step1.auth-only.json; step 2: test_data/TD-TC-002483.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-002484 |  | PASS | step 1: test_data/TD-TC-002484.step1.auth-only.json; step 2: test_data/TD-TC-002484.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-002485 |  | PASS | step 1: test_data/TD-TC-002485.step1.auth-only.json; step 2: test_data/TD-TC-002485.step2.completion.json; step 3: test_data/TD-TC-002485.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-002486 |  | PASS | step 1: test_data/TD-TC-002486.step1.auth-only.json; step 2: test_data/TD-TC-002486.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-002487 |  | PASS | test_data/TD-TC-002487.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-002489 |  | PASS | step 1: test_data/TD-TC-002489.step1.auth-only.json; step 2: test_data/TD-TC-002489.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-002490 |  | PASS | test_data/TD-TC-002490.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT | business_scenario | request | TC-002690 |  | PASS | test_data/TD-TC-002690.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@MAIL_ORDER-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request | TC-002682 |  | PASS | test_data/TD-TC-002682.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002649 |  | PASS | test_data/TD-TC-002649.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002650 |  | PASS | test_data/TD-TC-002650.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002651 |  | PASS | step 1: test_data/TD-TC-002651.step1.auth-only.json; step 2: test_data/TD-TC-002651.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002652 |  | PASS | step 1: test_data/TD-TC-002652.step1.auth-only.json; step 2: test_data/TD-TC-002652.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002653 |  | PASS | step 1: test_data/TD-TC-002653.step1.auth-only.json; step 2: test_data/TD-TC-002653.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002654 |  | PASS | step 1: test_data/TD-TC-002654.step1.auth-only.json; step 2: test_data/TD-TC-002654.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002655 |  | PASS | step 1: test_data/TD-TC-002655.step1.auth-only.json; step 2: test_data/TD-TC-002655.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-002491 |  | PASS | test_data/TD-TC-002491.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-002492 |  | PASS | test_data/TD-TC-002492.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-002493 |  | PASS | step 1: test_data/TD-TC-002493.step1.auth-only.json; step 2: test_data/TD-TC-002493.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-002494 |  | PASS | step 1: test_data/TD-TC-002494.step1.auth-only.json; step 2: test_data/TD-TC-002494.step2.completion.json; step 3: test_data/TD-TC-002494.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-002495 |  | PASS | step 1: test_data/TD-TC-002495.step1.auth-only.json; step 2: test_data/TD-TC-002495.step2.completion.json; step 3: test_data/TD-TC-002495.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-002496 |  | PASS | step 1: test_data/TD-TC-002496.step1.auth-only.json; step 2: test_data/TD-TC-002496.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-002497 |  | PASS | step 1: test_data/TD-TC-002497.step1.auth-only.json; step 2: test_data/TD-TC-002497.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-002498 |  | PASS | step 1: test_data/TD-TC-002498.step1.auth-only.json; step 2: test_data/TD-TC-002498.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-002499 |  | PASS | step 1: test_data/TD-TC-002499.step1.auth-only.json; step 2: test_data/TD-TC-002499.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-002500 |  | PASS | step 1: test_data/TD-TC-002500.step1.auth-only.json; step 2: test_data/TD-TC-002500.step2.completion.json; step 3: test_data/TD-TC-002500.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-002501 |  | PASS | step 1: test_data/TD-TC-002501.step1.auth-only.json; step 2: test_data/TD-TC-002501.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-002502 |  | PASS | test_data/TD-TC-002502.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-002503 |  | PASS | step 1: test_data/TD-TC-002503.step1.auth-only.json; step 2: test_data/TD-TC-002503.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS | business_scenario | request | TC-002504 |  | PASS | test_data/TD-TC-002504.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@MAIL_ORDER-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request | TC-002693 |  | PASS | test_data/TD-TC-002693.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002656 |  | PASS | test_data/TD-TC-002656.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002657 |  | PASS | test_data/TD-TC-002657.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002658 |  | PASS | step 1: test_data/TD-TC-002658.step1.auth-only.json; step 2: test_data/TD-TC-002658.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002659 |  | PASS | step 1: test_data/TD-TC-002659.step1.auth-only.json; step 2: test_data/TD-TC-002659.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002660 |  | PASS | step 1: test_data/TD-TC-002660.step1.auth-only.json; step 2: test_data/TD-TC-002660.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002661 |  | PASS | step 1: test_data/TD-TC-002661.step1.auth-only.json; step 2: test_data/TD-TC-002661.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002662 |  | PASS | step 1: test_data/TD-TC-002662.step1.auth-only.json; step 2: test_data/TD-TC-002662.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002681 |  | PASS | test_data/TD-TC-002681.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-002540 |  | PASS | test_data/TD-TC-002540.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-002541 |  | PASS | test_data/TD-TC-002541.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-002542 |  | PASS | step 1: test_data/TD-TC-002542.step1.auth-only.json; step 2: test_data/TD-TC-002542.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-002543 |  | PASS | step 1: test_data/TD-TC-002543.step1.auth-only.json; step 2: test_data/TD-TC-002543.step2.completion.json; step 3: test_data/TD-TC-002543.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-002544 |  | PASS | step 1: test_data/TD-TC-002544.step1.auth-only.json; step 2: test_data/TD-TC-002544.step2.completion.json; step 3: test_data/TD-TC-002544.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-002545 |  | PASS | step 1: test_data/TD-TC-002545.step1.auth-only.json; step 2: test_data/TD-TC-002545.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-002546 |  | PASS | step 1: test_data/TD-TC-002546.step1.auth-only.json; step 2: test_data/TD-TC-002546.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-002547 |  | PASS | step 1: test_data/TD-TC-002547.step1.auth-only.json; step 2: test_data/TD-TC-002547.step2.completion.json; step 3: test_data/TD-TC-002547.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-002548 |  | PASS | step 1: test_data/TD-TC-002548.step1.auth-only.json; step 2: test_data/TD-TC-002548.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-002549 |  | PASS | step 1: test_data/TD-TC-002549.step1.auth-only.json; step 2: test_data/TD-TC-002549.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_FALLBACK | business_scenario | request | TC-002550 |  | PASS | test_data/TD-TC-002550.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-002505 |  | PASS | test_data/TD-TC-002505.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-002506 |  | PASS | test_data/TD-TC-002506.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-002507 |  | PASS | step 1: test_data/TD-TC-002507.step1.auth-only.json; step 2: test_data/TD-TC-002507.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-002508 |  | PASS | step 1: test_data/TD-TC-002508.step1.auth-only.json; step 2: test_data/TD-TC-002508.step2.completion.json; step 3: test_data/TD-TC-002508.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-002509 |  | PASS | step 1: test_data/TD-TC-002509.step1.auth-only.json; step 2: test_data/TD-TC-002509.step2.completion.json; step 3: test_data/TD-TC-002509.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-002510 |  | PASS | step 1: test_data/TD-TC-002510.step1.auth-only.json; step 2: test_data/TD-TC-002510.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-002511 |  | PASS | step 1: test_data/TD-TC-002511.step1.auth-only.json; step 2: test_data/TD-TC-002511.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-002512 |  | PASS | step 1: test_data/TD-TC-002512.step1.auth-only.json; step 2: test_data/TD-TC-002512.step2.completion.json; step 3: test_data/TD-TC-002512.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-002513 |  | PASS | step 1: test_data/TD-TC-002513.step1.auth-only.json; step 2: test_data/TD-TC-002513.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-002515 |  | PASS | step 1: test_data/TD-TC-002515.step1.auth-only.json; step 2: test_data/TD-TC-002515.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-002516 |  | PASS | test_data/TD-TC-002516.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-002688 |  | PASS | test_data/TD-TC-002688.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002663 |  | PASS | test_data/TD-TC-002663.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002664 |  | PASS | test_data/TD-TC-002664.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002665 |  | PASS | step 1: test_data/TD-TC-002665.step1.auth-only.json; step 2: test_data/TD-TC-002665.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002666 |  | PASS | step 1: test_data/TD-TC-002666.step1.auth-only.json; step 2: test_data/TD-TC-002666.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002667 |  | PASS | step 1: test_data/TD-TC-002667.step1.auth-only.json; step 2: test_data/TD-TC-002667.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-002528 |  | PASS | test_data/TD-TC-002528.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-002529 |  | PASS | test_data/TD-TC-002529.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-002530 |  | PASS | step 1: test_data/TD-TC-002530.step1.auth-only.json; step 2: test_data/TD-TC-002530.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-002531 |  | PASS | step 1: test_data/TD-TC-002531.step1.auth-only.json; step 2: test_data/TD-TC-002531.step2.completion.json; step 3: test_data/TD-TC-002531.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-002532 |  | PASS | step 1: test_data/TD-TC-002532.step1.auth-only.json; step 2: test_data/TD-TC-002532.step2.completion.json; step 3: test_data/TD-TC-002532.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-002533 |  | PASS | step 1: test_data/TD-TC-002533.step1.auth-only.json; step 2: test_data/TD-TC-002533.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-002534 |  | PASS | step 1: test_data/TD-TC-002534.step1.auth-only.json; step 2: test_data/TD-TC-002534.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-002535 |  | PASS | step 1: test_data/TD-TC-002535.step1.auth-only.json; step 2: test_data/TD-TC-002535.step2.completion.json; step 3: test_data/TD-TC-002535.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-002536 |  | PASS | step 1: test_data/TD-TC-002536.step1.auth-only.json; step 2: test_data/TD-TC-002536.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-002538 |  | PASS | step 1: test_data/TD-TC-002538.step1.auth-only.json; step 2: test_data/TD-TC-002538.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MANUAL | business_scenario | request | TC-002539 |  | PASS | test_data/TD-TC-002539.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002294 |  | PASS | test_data/TD-TC-002294.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002296 |  | PASS | test_data/TD-TC-002296.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002297 |  | PASS | test_data/TD-TC-002297.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002298 |  | PASS | test_data/TD-TC-002298.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002299 |  | PASS | test_data/TD-TC-002299.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002301 |  | PASS | test_data/TD-TC-002301.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002302 |  | PASS | test_data/TD-TC-002302.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002303 |  | PASS | test_data/TD-TC-002303.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002304 |  | PASS | test_data/TD-TC-002304.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002310 |  | PASS | test_data/TD-TC-002310.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002311 |  | PASS | test_data/TD-TC-002311.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002312 |  | PASS | test_data/TD-TC-002312.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002313 |  | PASS | test_data/TD-TC-002313.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002314 |  | REJECT | test_data/TD-TC-002314.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002315 |  | REJECT | test_data/TD-TC-002315.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002316 |  | PASS | test_data/TD-TC-002316.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002319 |  | PASS | test_data/TD-TC-002319.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002320 |  | PASS | step 1: test_data/TD-TC-002320.step1.purchase.json; step 2: test_data/TD-TC-002320.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002321 |  | PASS | step 1: test_data/TD-TC-002321.step1.purchase.json; step 2: test_data/TD-TC-002321.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002322 |  | PASS | step 1: test_data/TD-TC-002322.step1.purchase.json; step 2: test_data/TD-TC-002322.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002323 |  | PASS | step 1: test_data/TD-TC-002323.step1.purchase.json; step 2: test_data/TD-TC-002323.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002324 |  | PASS | step 1: test_data/TD-TC-002324.step1.purchase.json; step 2: test_data/TD-TC-002324.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002325 |  | PASS | step 1: test_data/TD-TC-002325.step1.purchase.json; step 2: test_data/TD-TC-002325.step2.timeout-reversal.json; step 3: test_data/TD-TC-002325.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002326 |  | PASS | step 1: test_data/TD-TC-002326.step1.purchase.json; step 2: test_data/TD-TC-002326.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002327 |  | PASS | step 1: test_data/TD-TC-002327.step1.purchase.json; step 2: test_data/TD-TC-002327.step2.timeout-reversal.json; step 3: test_data/TD-TC-002327.step3.timeout-reversal.json; step 4: test_data/TD-TC-002327.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002328 |  | PASS | step 1: test_data/TD-TC-002328.step1.purchase.json; step 2: test_data/TD-TC-002328.step2.reversal.json; step 3: test_data/TD-TC-002328.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002329 |  | PASS | step 1: test_data/TD-TC-002329.step1.purchase.json; step 2: test_data/TD-TC-002329.step2.timeout-reversal.json; step 3: test_data/TD-TC-002329.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002330 |  | PASS | step 1: test_data/TD-TC-002330.step1.purchase.json; step 2: test_data/TD-TC-002330.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002333 |  | PASS | test_data/TD-TC-002333.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002334 |  | PASS | test_data/TD-TC-002334.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002335 |  | PASS | test_data/TD-TC-002335.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002633 |  | PASS | test_data/TD-TC-002633.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002634 |  | PASS | test_data/TD-TC-002634.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002637 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002639 |  | PASS | test_data/TD-TC-002639.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002430 |  | PASS | test_data/TD-TC-002430.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002432 |  | PASS | test_data/TD-TC-002432.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002433 |  | PASS | test_data/TD-TC-002433.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002434 |  | PASS | test_data/TD-TC-002434.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002435 |  | PASS | test_data/TD-TC-002435.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002437 |  | PASS | test_data/TD-TC-002437.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002438 |  | PASS | test_data/TD-TC-002438.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002439 |  | PASS | test_data/TD-TC-002439.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002440 |  | PASS | test_data/TD-TC-002440.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002446 |  | PASS | test_data/TD-TC-002446.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002447 |  | PASS | test_data/TD-TC-002447.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002448 |  | PASS | test_data/TD-TC-002448.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002449 |  | PASS | test_data/TD-TC-002449.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002450 |  | REJECT | test_data/TD-TC-002450.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002451 |  | REJECT | test_data/TD-TC-002451.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002452 |  | PASS | test_data/TD-TC-002452.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002455 |  | PASS | test_data/TD-TC-002455.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002456 |  | PASS | test_data/TD-TC-002456.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002457 |  | PASS | step 1: test_data/TD-TC-002457.step1.purchase.json; step 2: test_data/TD-TC-002457.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002458 |  | PASS | step 1: test_data/TD-TC-002458.step1.purchase.json; step 2: test_data/TD-TC-002458.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002459 |  | PASS | step 1: test_data/TD-TC-002459.step1.purchase.json; step 2: test_data/TD-TC-002459.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002460 |  | PASS | step 1: test_data/TD-TC-002460.step1.purchase.json; step 2: test_data/TD-TC-002460.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002461 |  | PASS | step 1: test_data/TD-TC-002461.step1.purchase.json; step 2: test_data/TD-TC-002461.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002462 |  | PASS | step 1: test_data/TD-TC-002462.step1.purchase.json; step 2: test_data/TD-TC-002462.step2.timeout-reversal.json; step 3: test_data/TD-TC-002462.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002463 |  | PASS | step 1: test_data/TD-TC-002463.step1.purchase.json; step 2: test_data/TD-TC-002463.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002464 |  | PASS | step 1: test_data/TD-TC-002464.step1.purchase.json; step 2: test_data/TD-TC-002464.step2.timeout-reversal.json; step 3: test_data/TD-TC-002464.step3.timeout-reversal.json; step 4: test_data/TD-TC-002464.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002465 |  | PASS | step 1: test_data/TD-TC-002465.step1.purchase.json; step 2: test_data/TD-TC-002465.step2.reversal.json; step 3: test_data/TD-TC-002465.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002466 |  | PASS | step 1: test_data/TD-TC-002466.step1.purchase.json; step 2: test_data/TD-TC-002466.step2.timeout-reversal.json; step 3: test_data/TD-TC-002466.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002467 |  | PASS | step 1: test_data/TD-TC-002467.step1.purchase.json; step 2: test_data/TD-TC-002467.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002470 |  | PASS | test_data/TD-TC-002470.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002471 |  | PASS | test_data/TD-TC-002471.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-002472 |  | PASS | test_data/TD-TC-002472.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002641 |  | PASS | test_data/TD-TC-002641.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002642 |  | PASS | test_data/TD-TC-002642.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002645 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002647 |  | PASS | test_data/TD-TC-002647.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002121 |  | PASS | test_data/TD-TC-002121.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002123 |  | PASS | test_data/TD-TC-002123.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002124 |  | PASS | test_data/TD-TC-002124.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002125 |  | PASS | test_data/TD-TC-002125.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002126 |  | PASS | test_data/TD-TC-002126.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002128 |  | PASS | test_data/TD-TC-002128.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002129 |  | PASS | test_data/TD-TC-002129.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002130 |  | PASS | test_data/TD-TC-002130.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002131 |  | PASS | test_data/TD-TC-002131.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002138 |  | PASS | test_data/TD-TC-002138.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002139 |  | PASS | test_data/TD-TC-002139.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002140 |  | PASS | test_data/TD-TC-002140.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002141 |  | PASS | test_data/TD-TC-002141.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002142 |  | REJECT | test_data/TD-TC-002142.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002143 |  | REJECT | test_data/TD-TC-002143.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002144 |  | PASS | test_data/TD-TC-002144.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002145 |  | PASS | test_data/TD-TC-002145.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002149 |  | PASS | test_data/TD-TC-002149.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002150 |  | PASS | step 1: test_data/TD-TC-002150.step1.purchase.json; step 2: test_data/TD-TC-002150.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002151 |  | PASS | step 1: test_data/TD-TC-002151.step1.purchase.json; step 2: test_data/TD-TC-002151.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002152 |  | PASS | step 1: test_data/TD-TC-002152.step1.purchase.json; step 2: test_data/TD-TC-002152.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002153 |  | PASS | step 1: test_data/TD-TC-002153.step1.purchase.json; step 2: test_data/TD-TC-002153.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002154 |  | PASS | step 1: test_data/TD-TC-002154.step1.purchase.json; step 2: test_data/TD-TC-002154.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002155 |  | PASS | step 1: test_data/TD-TC-002155.step1.purchase.json; step 2: test_data/TD-TC-002155.step2.timeout-reversal.json; step 3: test_data/TD-TC-002155.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002156 |  | PASS | step 1: test_data/TD-TC-002156.step1.purchase.json; step 2: test_data/TD-TC-002156.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002157 |  | PASS | step 1: test_data/TD-TC-002157.step1.purchase.json; step 2: test_data/TD-TC-002157.step2.timeout-reversal.json; step 3: test_data/TD-TC-002157.step3.timeout-reversal.json; step 4: test_data/TD-TC-002157.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002158 |  | PASS | step 1: test_data/TD-TC-002158.step1.purchase.json; step 2: test_data/TD-TC-002158.step2.reversal.json; step 3: test_data/TD-TC-002158.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002159 |  | PASS | step 1: test_data/TD-TC-002159.step1.purchase.json; step 2: test_data/TD-TC-002159.step2.timeout-reversal.json; step 3: test_data/TD-TC-002159.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002160 |  | PASS | step 1: test_data/TD-TC-002160.step1.purchase.json; step 2: test_data/TD-TC-002160.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002163 |  | PASS | test_data/TD-TC-002163.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002164 |  | PASS | test_data/TD-TC-002164.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002165 |  | PASS | test_data/TD-TC-002165.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002685 |  | PASS | test_data/TD-TC-002685.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002689 |  | PASS | test_data/TD-TC-002689.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT | business_scenario | request | TC-002691 |  | PASS | test_data/TD-TC-002691.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@MAIL_ORDER-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@MCC_5542 | business_scenario | request | TC-002678 |  | PASS | test_data/TD-TC-002678.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002600 |  | PASS | test_data/TD-TC-002600.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002601 |  | PASS | test_data/TD-TC-002601.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002604 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002606 |  | PASS | test_data/TD-TC-002606.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED | business_scenario | request | TC-002680 |  | PASS | test_data/TD-TC-002680.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002169 |  | PASS | test_data/TD-TC-002169.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002171 |  | PASS | test_data/TD-TC-002171.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002172 |  | PASS | test_data/TD-TC-002172.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002173 |  | PASS | test_data/TD-TC-002173.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002174 |  | PASS | test_data/TD-TC-002174.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002176 |  | PASS | test_data/TD-TC-002176.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002177 |  | PASS | test_data/TD-TC-002177.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002178 |  | PASS | test_data/TD-TC-002178.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002179 |  | PASS | test_data/TD-TC-002179.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002185 |  | PASS | test_data/TD-TC-002185.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002186 |  | PASS | test_data/TD-TC-002186.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002187 |  | PASS | test_data/TD-TC-002187.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002188 |  | PASS | test_data/TD-TC-002188.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002189 |  | REJECT | test_data/TD-TC-002189.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002190 |  | REJECT | test_data/TD-TC-002190.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002191 |  | PASS | test_data/TD-TC-002191.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002195 |  | PASS | test_data/TD-TC-002195.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002196 |  | PASS | step 1: test_data/TD-TC-002196.step1.purchase.json; step 2: test_data/TD-TC-002196.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002197 |  | PASS | step 1: test_data/TD-TC-002197.step1.purchase.json; step 2: test_data/TD-TC-002197.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002198 |  | PASS | step 1: test_data/TD-TC-002198.step1.purchase.json; step 2: test_data/TD-TC-002198.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002199 |  | PASS | step 1: test_data/TD-TC-002199.step1.purchase.json; step 2: test_data/TD-TC-002199.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002200 |  | PASS | step 1: test_data/TD-TC-002200.step1.purchase.json; step 2: test_data/TD-TC-002200.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002201 |  | PASS | step 1: test_data/TD-TC-002201.step1.purchase.json; step 2: test_data/TD-TC-002201.step2.timeout-reversal.json; step 3: test_data/TD-TC-002201.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002202 |  | PASS | step 1: test_data/TD-TC-002202.step1.purchase.json; step 2: test_data/TD-TC-002202.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002203 |  | PASS | step 1: test_data/TD-TC-002203.step1.purchase.json; step 2: test_data/TD-TC-002203.step2.timeout-reversal.json; step 3: test_data/TD-TC-002203.step3.timeout-reversal.json; step 4: test_data/TD-TC-002203.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002204 |  | PASS | step 1: test_data/TD-TC-002204.step1.purchase.json; step 2: test_data/TD-TC-002204.step2.reversal.json; step 3: test_data/TD-TC-002204.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002205 |  | PASS | step 1: test_data/TD-TC-002205.step1.purchase.json; step 2: test_data/TD-TC-002205.step2.timeout-reversal.json; step 3: test_data/TD-TC-002205.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002206 |  | PASS | step 1: test_data/TD-TC-002206.step1.purchase.json; step 2: test_data/TD-TC-002206.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002209 |  | PASS | test_data/TD-TC-002209.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002210 |  | PASS | test_data/TD-TC-002210.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002211 |  | PASS | test_data/TD-TC-002211.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS | business_scenario | request | TC-002692 |  | PASS | test_data/TD-TC-002692.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@MCC_5542 | business_scenario | request | TC-002679 |  | PASS | test_data/TD-TC-002679.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request | TC-002684 |  | PASS | test_data/TD-TC-002684.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002608 |  | PASS | test_data/TD-TC-002608.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002609 |  | PASS | test_data/TD-TC-002609.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002612 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED | business_scenario | request | TC-002614 |  | PASS | test_data/TD-TC-002614.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002385 |  | PASS | test_data/TD-TC-002385.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002387 |  | PASS | test_data/TD-TC-002387.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002388 |  | PASS | test_data/TD-TC-002388.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002389 |  | PASS | test_data/TD-TC-002389.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002390 |  | PASS | test_data/TD-TC-002390.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002392 |  | PASS | test_data/TD-TC-002392.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002393 |  | PASS | test_data/TD-TC-002393.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002394 |  | PASS | test_data/TD-TC-002394.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002395 |  | PASS | test_data/TD-TC-002395.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002401 |  | PASS | test_data/TD-TC-002401.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002402 |  | PASS | test_data/TD-TC-002402.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002403 |  | PASS | test_data/TD-TC-002403.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002404 |  | PASS | test_data/TD-TC-002404.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002405 |  | REJECT | test_data/TD-TC-002405.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002406 |  | REJECT | test_data/TD-TC-002406.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002407 |  | PASS | test_data/TD-TC-002407.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002410 |  | PASS | test_data/TD-TC-002410.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002411 |  | PASS | step 1: test_data/TD-TC-002411.step1.purchase.json; step 2: test_data/TD-TC-002411.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002412 |  | PASS | step 1: test_data/TD-TC-002412.step1.purchase.json; step 2: test_data/TD-TC-002412.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002413 |  | PASS | step 1: test_data/TD-TC-002413.step1.purchase.json; step 2: test_data/TD-TC-002413.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002414 |  | PASS | step 1: test_data/TD-TC-002414.step1.purchase.json; step 2: test_data/TD-TC-002414.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002415 |  | PASS | step 1: test_data/TD-TC-002415.step1.purchase.json; step 2: test_data/TD-TC-002415.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002416 |  | PASS | step 1: test_data/TD-TC-002416.step1.purchase.json; step 2: test_data/TD-TC-002416.step2.timeout-reversal.json; step 3: test_data/TD-TC-002416.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002417 |  | PASS | step 1: test_data/TD-TC-002417.step1.purchase.json; step 2: test_data/TD-TC-002417.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002418 |  | PASS | step 1: test_data/TD-TC-002418.step1.purchase.json; step 2: test_data/TD-TC-002418.step2.timeout-reversal.json; step 3: test_data/TD-TC-002418.step3.timeout-reversal.json; step 4: test_data/TD-TC-002418.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002419 |  | PASS | step 1: test_data/TD-TC-002419.step1.purchase.json; step 2: test_data/TD-TC-002419.step2.reversal.json; step 3: test_data/TD-TC-002419.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002420 |  | PASS | step 1: test_data/TD-TC-002420.step1.purchase.json; step 2: test_data/TD-TC-002420.step2.timeout-reversal.json; step 3: test_data/TD-TC-002420.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002421 |  | PASS | step 1: test_data/TD-TC-002421.step1.purchase.json; step 2: test_data/TD-TC-002421.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002424 |  | PASS | test_data/TD-TC-002424.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002425 |  | PASS | test_data/TD-TC-002425.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK | business_scenario | request | TC-002426 |  | PASS | test_data/TD-TC-002426.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002215 |  | PASS | test_data/TD-TC-002215.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002217 |  | PASS | test_data/TD-TC-002217.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002218 |  | PASS | test_data/TD-TC-002218.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002219 |  | PASS | test_data/TD-TC-002219.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002220 |  | PASS | test_data/TD-TC-002220.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002222 |  | PASS | test_data/TD-TC-002222.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002223 |  | PASS | test_data/TD-TC-002223.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002224 |  | PASS | test_data/TD-TC-002224.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002225 |  | PASS | test_data/TD-TC-002225.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002232 |  | PASS | test_data/TD-TC-002232.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002233 |  | PASS | test_data/TD-TC-002233.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002234 |  | PASS | test_data/TD-TC-002234.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002235 |  | PASS | test_data/TD-TC-002235.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002236 |  | PASS | test_data/TD-TC-002236.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002237 |  | REJECT | test_data/TD-TC-002237.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002238 |  | REJECT | test_data/TD-TC-002238.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002239 |  | PASS | test_data/TD-TC-002239.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002242 |  | PASS | test_data/TD-TC-002242.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002243 |  | PASS | test_data/TD-TC-002243.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002244 |  | PASS | test_data/TD-TC-002244.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002245 |  | PASS | step 1: test_data/TD-TC-002245.step1.purchase.json; step 2: test_data/TD-TC-002245.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002246 |  | PASS | step 1: test_data/TD-TC-002246.step1.purchase.json; step 2: test_data/TD-TC-002246.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002247 |  | PASS | step 1: test_data/TD-TC-002247.step1.purchase.json; step 2: test_data/TD-TC-002247.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002248 |  | PASS | step 1: test_data/TD-TC-002248.step1.purchase.json; step 2: test_data/TD-TC-002248.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002249 |  | PASS | step 1: test_data/TD-TC-002249.step1.purchase.json; step 2: test_data/TD-TC-002249.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002250 |  | PASS | step 1: test_data/TD-TC-002250.step1.purchase.json; step 2: test_data/TD-TC-002250.step2.timeout-reversal.json; step 3: test_data/TD-TC-002250.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002251 |  | PASS | step 1: test_data/TD-TC-002251.step1.purchase.json; step 2: test_data/TD-TC-002251.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002252 |  | PASS | step 1: test_data/TD-TC-002252.step1.purchase.json; step 2: test_data/TD-TC-002252.step2.timeout-reversal.json; step 3: test_data/TD-TC-002252.step3.timeout-reversal.json; step 4: test_data/TD-TC-002252.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002253 |  | PASS | step 1: test_data/TD-TC-002253.step1.purchase.json; step 2: test_data/TD-TC-002253.step2.reversal.json; step 3: test_data/TD-TC-002253.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002254 |  | PASS | step 1: test_data/TD-TC-002254.step1.purchase.json; step 2: test_data/TD-TC-002254.step2.timeout-reversal.json; step 3: test_data/TD-TC-002254.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002255 |  | PASS | step 1: test_data/TD-TC-002255.step1.purchase.json; step 2: test_data/TD-TC-002255.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002258 |  | PASS | test_data/TD-TC-002258.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002259 |  | PASS | test_data/TD-TC-002259.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002260 |  | PASS | test_data/TD-TC-002260.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002264 |  | PASS | test_data/TD-TC-002264.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002280 |  | PASS | test_data/TD-TC-002280.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002289 |  | PASS | test_data/TD-TC-002289.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002290 |  | PASS | test_data/TD-TC-002290.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002291 |  | PASS | test_data/TD-TC-002291.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002292 |  | PASS | test_data/TD-TC-002292.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE | business_scenario | request | TC-002293 |  | PASS | test_data/TD-TC-002293.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@GENERAL_RETAIL-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@HOSPITALITY-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@MAIL_ORDER-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002616 |  | PASS | test_data/TD-TC-002616.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002617 |  | PASS | test_data/TD-TC-002617.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002620 |  | PASS |  | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002622 |  | PASS | test_data/TD-TC-002622.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED | business_scenario | request | TC-002624 |  | PASS | test_data/TD-TC-002624.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@SUPERMARKET-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@UTILITIES-UNATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002339 |  | PASS | test_data/TD-TC-002339.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002341 |  | PASS | test_data/TD-TC-002341.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002342 |  | PASS | test_data/TD-TC-002342.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002343 |  | PASS | test_data/TD-TC-002343.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002344 |  | PASS | test_data/TD-TC-002344.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002346 |  | PASS | test_data/TD-TC-002346.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002347 |  | PASS | test_data/TD-TC-002347.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002348 |  | PASS | test_data/TD-TC-002348.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002349 |  | PASS | test_data/TD-TC-002349.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002356 |  | PASS | test_data/TD-TC-002356.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002357 |  | PASS | test_data/TD-TC-002357.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002358 |  | PASS | test_data/TD-TC-002358.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002359 |  | PASS | test_data/TD-TC-002359.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002360 |  | REJECT | test_data/TD-TC-002360.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002361 |  | REJECT | test_data/TD-TC-002361.json | FULLY_TRACED | dev_approved / dev_approved / pending_review |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002362 |  | PASS | test_data/TD-TC-002362.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002365 |  | PASS | test_data/TD-TC-002365.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002366 |  | PASS | step 1: test_data/TD-TC-002366.step1.purchase.json; step 2: test_data/TD-TC-002366.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002367 |  | PASS | step 1: test_data/TD-TC-002367.step1.purchase.json; step 2: test_data/TD-TC-002367.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002368 |  | PASS | step 1: test_data/TD-TC-002368.step1.purchase.json; step 2: test_data/TD-TC-002368.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002369 |  | PASS | step 1: test_data/TD-TC-002369.step1.purchase.json; step 2: test_data/TD-TC-002369.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002370 |  | PASS | step 1: test_data/TD-TC-002370.step1.purchase.json; step 2: test_data/TD-TC-002370.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002371 |  | PASS | step 1: test_data/TD-TC-002371.step1.purchase.json; step 2: test_data/TD-TC-002371.step2.timeout-reversal.json; step 3: test_data/TD-TC-002371.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002372 |  | PASS | step 1: test_data/TD-TC-002372.step1.purchase.json; step 2: test_data/TD-TC-002372.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002373 |  | PASS | step 1: test_data/TD-TC-002373.step1.purchase.json; step 2: test_data/TD-TC-002373.step2.timeout-reversal.json; step 3: test_data/TD-TC-002373.step3.timeout-reversal.json; step 4: test_data/TD-TC-002373.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002374 |  | PASS | step 1: test_data/TD-TC-002374.step1.purchase.json; step 2: test_data/TD-TC-002374.step2.reversal.json; step 3: test_data/TD-TC-002374.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002375 |  | PASS | step 1: test_data/TD-TC-002375.step1.purchase.json; step 2: test_data/TD-TC-002375.step2.timeout-reversal.json; step 3: test_data/TD-TC-002375.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002376 |  | PASS | step 1: test_data/TD-TC-002376.step1.purchase.json; step 2: test_data/TD-TC-002376.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002379 |  | PASS | test_data/TD-TC-002379.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002380 |  | PASS | test_data/TD-TC-002380.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL | business_scenario | request | TC-002381 |  | PASS | test_data/TD-TC-002381.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002579 |  | PASS | test_data/TD-TC-002579.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002580 |  | PASS | step 1: test_data/TD-TC-002580.step1.return.json; step 2: test_data/TD-TC-002580.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002581 |  | PASS | step 1: test_data/TD-TC-002581.step1.return.json; step 2: test_data/TD-TC-002581.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002582 |  | PASS | step 1: test_data/TD-TC-002582.step1.return.json; step 2: test_data/TD-TC-002582.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-002583 |  | PASS | test_data/TD-TC-002583.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-002595 |  | PASS | test_data/TD-TC-002595.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-002596 |  | PASS | step 1: test_data/TD-TC-002596.step1.return.json; step 2: test_data/TD-TC-002596.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-002597 |  | PASS | step 1: test_data/TD-TC-002597.step1.return.json; step 2: test_data/TD-TC-002597.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-002598 |  | PASS | step 1: test_data/TD-TC-002598.step1.return.json; step 2: test_data/TD-TC-002598.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-002599 |  | PASS | test_data/TD-TC-002599.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACT | business_scenario | request | TC-002562 |  | PASS | test_data/TD-TC-002562.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACT | business_scenario | request | TC-002563 |  | PASS | step 1: test_data/TD-TC-002563.step1.return.json; step 2: test_data/TD-TC-002563.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACT | business_scenario | request | TC-002564 |  | PASS | step 1: test_data/TD-TC-002564.step1.return.json; step 2: test_data/TD-TC-002564.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACT | business_scenario | request | TC-002565 |  | PASS | step 1: test_data/TD-TC-002565.step1.return.json; step 2: test_data/TD-TC-002565.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACT | business_scenario | request | TC-002566 |  | PASS | test_data/TD-TC-002566.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACT | business_scenario | request | TC-002567 |  | PASS | test_data/TD-TC-002567.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACT | business_scenario | request | TC-002686 |  | PASS | test_data/TD-TC-002686.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACT@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACT@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED | business_scenario | request | TC-002683 |  | PASS | test_data/TD-TC-002683.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACT@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-002568 |  | PASS | test_data/TD-TC-002568.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-002569 |  | PASS | step 1: test_data/TD-TC-002569.step1.return.json; step 2: test_data/TD-TC-002569.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-002570 |  | PASS | step 1: test_data/TD-TC-002570.step1.return.json; step 2: test_data/TD-TC-002570.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-002571 |  | PASS | step 1: test_data/TD-TC-002571.step1.return.json; step 2: test_data/TD-TC-002571.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-002572 |  | PASS | test_data/TD-TC-002572.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-002573 |  | PASS | test_data/TD-TC-002573.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACTLESS | business_scenario | request | TC-002687 |  | PASS | test_data/TD-TC-002687.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACTLESS@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACTLESS@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_FALLBACK | business_scenario | request | TC-002590 |  | PASS | test_data/TD-TC-002590.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_FALLBACK | business_scenario | request | TC-002591 |  | PASS | step 1: test_data/TD-TC-002591.step1.return.json; step 2: test_data/TD-TC-002591.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_FALLBACK | business_scenario | request | TC-002592 |  | PASS | step 1: test_data/TD-TC-002592.step1.return.json; step 2: test_data/TD-TC-002592.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_FALLBACK | business_scenario | request | TC-002593 |  | PASS | step 1: test_data/TD-TC-002593.step1.return.json; step 2: test_data/TD-TC-002593.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_FALLBACK | business_scenario | request | TC-002594 |  | PASS | test_data/TD-TC-002594.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_FALLBACK@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_FALLBACK@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-MAGSTRIPE | business_scenario | request | TC-002574 |  | PASS | test_data/TD-TC-002574.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-MAGSTRIPE | business_scenario | request | TC-002575 |  | PASS | step 1: test_data/TD-TC-002575.step1.return.json; step 2: test_data/TD-TC-002575.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-MAGSTRIPE | business_scenario | request | TC-002576 |  | PASS | step 1: test_data/TD-TC-002576.step1.return.json; step 2: test_data/TD-TC-002576.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-MAGSTRIPE | business_scenario | request | TC-002577 |  | PASS | step 1: test_data/TD-TC-002577.step1.return.json; step 2: test_data/TD-TC-002577.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-MAGSTRIPE | business_scenario | request | TC-002578 |  | PASS | test_data/TD-TC-002578.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-MANUAL | business_scenario | request | TC-002584 |  | PASS | test_data/TD-TC-002584.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-MANUAL | business_scenario | request | TC-002585 |  | PASS | step 1: test_data/TD-TC-002585.step1.return.json; step 2: test_data/TD-TC-002585.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-MANUAL | business_scenario | request | TC-002586 |  | PASS | step 1: test_data/TD-TC-002586.step1.return.json; step 2: test_data/TD-TC-002586.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-MANUAL | business_scenario | request | TC-002587 |  | PASS | step 1: test_data/TD-TC-002587.step1.return.json; step 2: test_data/TD-TC-002587.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-MANUAL | business_scenario | request | TC-002588 |  | PASS | test_data/TD-TC-002588.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-MANUAL | business_scenario | request | TC-002589 |  | PASS | step 1: test_data/TD-TC-002589.step1.return.json; step 2: test_data/TD-TC-002589.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-MANUAL@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-MANUAL@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-MANUAL@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-MANUAL@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-MANUAL@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-A47DDF5D | BUYPASS ATL105 MasterCard Fleet | TS-ATL105-FLEET-MASTERCARD-RETURN-MANUAL@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-A47DDF5D — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 MasterCard Fleet
Segment `UNMAPPED` · Source page 522 · Derivation `business_requirement`

- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002517** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe — TC-002517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002517.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002518** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe — TC-002518 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002518.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002519** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe — TC-002519 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002519.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002519.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002519.step2.completion.json`
  - **TC-002520** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe — TC-002520 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002520.step1.auth-only.json` — 5 segments, 120 elements (33 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002520.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002520.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-002520.step3.reversal.json`
  - **TC-002521** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe — TC-002521 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002521.step1.auth-only.json` — 5 segments, 120 elements (33 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002521.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002521.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002521.step3.timeout-reversal.json`
  - **TC-002522** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe — TC-002522 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002522.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002522.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002522.step2.completion.json`
  - **TC-002523** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe — TC-002523 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002523.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002523.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002523.step2.completion.json`
  - **TC-002524** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe — TC-002524 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002524.step1.auth-only.json` — 6 segments, 97 elements (31 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002524.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002524.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002524.step3.totals.json`
  - **TC-002525** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe — TC-002525 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002525.step1.auth-only.json` — 6 segments, 57 elements (16 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002525.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002525.step2.totals.json`
  - **TC-002526** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe — TC-002526 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002526.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002526.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002526.step2.completion.json`
  - **TC-002527** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe — TC-002527 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002527.json` — 5 segments, 40 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002668** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe — TC-002668 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002668.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002669** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe — TC-002669 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002669.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002670** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe — TC-002670 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002670.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002670.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002670.step2.completion.json`
  - **TC-002671** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe — TC-002671 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002671.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002671.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002671.step2.completion.json`
  - **TC-002672** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe — TC-002672 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002672.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002672.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002672.step2.completion.json`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002551** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-002551 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002551.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002552** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-002552 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002552.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002553** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-002553 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002553.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002553.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002553.step2.completion.json`
  - **TC-002554** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-002554 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002554.step1.auth-only.json` — 5 segments, 120 elements (33 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002554.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002554.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-002554.step3.reversal.json`
  - **TC-002555** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-002555 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002555.step1.auth-only.json` — 5 segments, 120 elements (33 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002555.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002555.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002555.step3.timeout-reversal.json`
  - **TC-002556** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-002556 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002556.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002556.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002556.step2.completion.json`
  - **TC-002557** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-002557 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002557.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002557.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002557.step2.completion.json`
  - **TC-002558** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-002558 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002558.step1.auth-only.json` — 6 segments, 97 elements (31 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002558.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002558.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002558.step3.totals.json`
  - **TC-002559** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-002559 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002559.step1.auth-only.json` — 6 segments, 57 elements (16 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002559.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002559.step2.totals.json`
  - **TC-002560** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-002560 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002560.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002560.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002560.step2.completion.json`
  - **TC-002561** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-002561 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002561.json` — 5 segments, 40 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002673** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-002673 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002673.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002674** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-002674 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002674.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002675** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-002675 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002675.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002675.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002675.step2.completion.json`
  - **TC-002676** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-002676 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002676.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002676.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002676.step2.completion.json`
  - **TC-002677** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device — TC-002677 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002677.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002677.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002677.step2.completion.json`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002476** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip — TC-002476 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002476.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002477** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip — TC-002477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002477.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002478** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip — TC-002478 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002478.step1.auth-only.json` — 6 segments, 92 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002478.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002478.step2.completion.json`
  - **TC-002479** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip — TC-002479 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002479.step1.auth-only.json` — 6 segments, 132 elements (38 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002479.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002479.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-002479.step3.reversal.json`
  - **TC-002480** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip — TC-002480 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002480.step1.auth-only.json` — 6 segments, 132 elements (38 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002480.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002480.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002480.step3.timeout-reversal.json`
  - **TC-002481** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip — TC-002481 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002481.step1.auth-only.json` — 6 segments, 92 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002481.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002481.step2.completion.json`
  - **TC-002482** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip — TC-002482 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002482.step1.auth-only.json` — 6 segments, 92 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002482.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002482.step2.completion.json`
  - **TC-002483** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip — TC-002483 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002483.step1.auth-only.json` — 6 segments, 95 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002483.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002483.step2.completion.json`
  - **TC-002484** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip — TC-002484 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002484.step1.auth-only.json` — 6 segments, 95 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002484.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002484.step2.completion.json`
  - **TC-002485** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip — TC-002485 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002485.step1.auth-only.json` — 7 segments, 109 elements (36 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002485.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002485.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002485.step3.totals.json`
  - **TC-002486** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip — TC-002486 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002486.step1.auth-only.json` — 7 segments, 69 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002486.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002486.step2.totals.json`
  - **TC-002487** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip — TC-002487 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002487.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002489** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip — TC-002489 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002489.step1.auth-only.json` — 6 segments, 92 elements (27 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002489.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002489.step2.completion.json`
  - **TC-002490** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip — TC-002490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002490.json` — 6 segments, 52 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002690** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip — TC-002690 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002690.json` — 6 segments, 45 elements (13 provisional, 0 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 088` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@MAIL_ORDER-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002682** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip — TC-002682 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002682.json` — 6 segments, 46 elements (15 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 088` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@PETROLEUM-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002649** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip — TC-002649 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002649.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002650** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip — TC-002650 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002650.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002651** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip — TC-002651 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002651.step1.auth-only.json` — 6 segments, 92 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002651.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002651.step2.completion.json`
  - **TC-002652** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip — TC-002652 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002652.step1.auth-only.json` — 6 segments, 92 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002652.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002652.step2.completion.json`
  - **TC-002653** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip — TC-002653 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002653.step1.auth-only.json` — 6 segments, 92 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002653.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002653.step2.completion.json`
  - **TC-002654** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip — TC-002654 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002654.step1.auth-only.json` — 6 segments, 95 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002654.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002654.step2.completion.json`
  - **TC-002655** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip — TC-002655 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002655.step1.auth-only.json` — 6 segments, 95 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002655.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002655.step2.completion.json`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACT@UTILITIES-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002491** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip — TC-002491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002491.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002492** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip — TC-002492 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002492.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002493** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip — TC-002493 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002493.step1.auth-only.json` — 6 segments, 92 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002493.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002493.step2.completion.json`
  - **TC-002494** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip — TC-002494 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002494.step1.auth-only.json` — 6 segments, 132 elements (38 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002494.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002494.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-002494.step3.reversal.json`
  - **TC-002495** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip — TC-002495 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002495.step1.auth-only.json` — 6 segments, 132 elements (38 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002495.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002495.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002495.step3.timeout-reversal.json`
  - **TC-002496** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip — TC-002496 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002496.step1.auth-only.json` — 6 segments, 92 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002496.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002496.step2.completion.json`
  - **TC-002497** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip — TC-002497 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002497.step1.auth-only.json` — 6 segments, 92 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002497.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002497.step2.completion.json`
  - **TC-002498** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip — TC-002498 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002498.step1.auth-only.json` — 6 segments, 95 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002498.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002498.step2.completion.json`
  - **TC-002499** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip — TC-002499 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002499.step1.auth-only.json` — 6 segments, 95 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002499.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002499.step2.completion.json`
  - **TC-002500** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip — TC-002500 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002500.step1.auth-only.json` — 7 segments, 109 elements (36 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002500.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002500.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002500.step3.totals.json`
  - **TC-002501** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip — TC-002501 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002501.step1.auth-only.json` — 7 segments, 69 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002501.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002501.step2.totals.json`
  - **TC-002502** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip — TC-002502 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002502.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002503** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip — TC-002503 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002503.step1.auth-only.json` — 6 segments, 92 elements (27 provisional, 7 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002503.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002503.step2.completion.json`
  - **TC-002504** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip — TC-002504 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002504.json` — 6 segments, 52 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@MAIL_ORDER-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002693** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip — TC-002693 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002693.json` — 7 segments, 48 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 088` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@PETROLEUM-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002656** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip — TC-002656 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002656.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002657** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip — TC-002657 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002657.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002658** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip — TC-002658 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002658.step1.auth-only.json` — 6 segments, 92 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002658.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002658.step2.completion.json`
  - **TC-002659** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip — TC-002659 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002659.step1.auth-only.json` — 6 segments, 92 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002659.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002659.step2.completion.json`
  - **TC-002660** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip — TC-002660 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002660.step1.auth-only.json` — 6 segments, 92 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002660.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002660.step2.completion.json`
  - **TC-002661** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip — TC-002661 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002661.step1.auth-only.json` — 6 segments, 95 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002661.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002661.step2.completion.json`
  - **TC-002662** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip — TC-002662 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002662.step1.auth-only.json` — 6 segments, 95 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002662.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002662.step2.completion.json`
  - **TC-002681** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip — TC-002681 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002681.json` — 6 segments, 46 elements (15 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_CONTACTLESS@UTILITIES-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_FALLBACK** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002540** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Chip Fallback — TC-002540 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002540.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002541** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Chip Fallback — TC-002541 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002541.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002542** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Chip Fallback — TC-002542 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002542.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002542.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002542.step2.completion.json`
  - **TC-002543** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Chip Fallback — TC-002543 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002543.step1.auth-only.json` — 5 segments, 120 elements (33 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002543.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002543.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-002543.step3.reversal.json`
  - **TC-002544** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Chip Fallback — TC-002544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002544.step1.auth-only.json` — 5 segments, 120 elements (33 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002544.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002544.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002544.step3.timeout-reversal.json`
  - **TC-002545** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Chip Fallback — TC-002545 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002545.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002545.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002545.step2.completion.json`
  - **TC-002546** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Chip Fallback — TC-002546 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002546.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002546.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002546.step2.completion.json`
  - **TC-002547** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Chip Fallback — TC-002547 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002547.step1.auth-only.json` — 6 segments, 97 elements (31 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002547.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002547.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002547.step3.totals.json`
  - **TC-002548** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Chip Fallback — TC-002548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002548.step1.auth-only.json` — 6 segments, 57 elements (16 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002548.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002548.step2.totals.json`
  - **TC-002549** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Chip Fallback — TC-002549 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002549.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002549.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002549.step2.completion.json`
  - **TC-002550** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Chip Fallback — TC-002550 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002550.json` — 5 segments, 40 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002505** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe — TC-002505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002505.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002506** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe — TC-002506 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002506.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002507** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe — TC-002507 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002507.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002507.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002507.step2.completion.json`
  - **TC-002508** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe — TC-002508 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002508.step1.auth-only.json` — 5 segments, 120 elements (33 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002508.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002508.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-002508.step3.reversal.json`
  - **TC-002509** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe — TC-002509 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002509.step1.auth-only.json` — 5 segments, 120 elements (33 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002509.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002509.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002509.step3.timeout-reversal.json`
  - **TC-002510** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe — TC-002510 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002510.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002510.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002510.step2.completion.json`
  - **TC-002511** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe — TC-002511 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002511.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002511.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002511.step2.completion.json`
  - **TC-002512** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe — TC-002512 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002512.step1.auth-only.json` — 6 segments, 97 elements (31 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002512.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002512.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002512.step3.totals.json`
  - **TC-002513** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe — TC-002513 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002513.step1.auth-only.json` — 6 segments, 57 elements (16 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002513.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002513.step2.totals.json`
  - **TC-002515** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe — TC-002515 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002515.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002515.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002515.step2.completion.json`
  - **TC-002516** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe — TC-002516 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002516.json` — 5 segments, 40 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002688** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe — TC-002688 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002688.json` — 5 segments, 32 elements (9 provisional, 0 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 075` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002663** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe — TC-002663 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002663.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002664** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe — TC-002664 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002664.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 5080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002665** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe — TC-002665 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002665.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002665.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002665.step2.completion.json`
  - **TC-002666** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe — TC-002666 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002666.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002666.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002666.step2.completion.json`
  - **TC-002667** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe — TC-002667 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002667.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone); `100.SegmentLength = 127` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002667.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002667.step2.completion.json`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MAGSTRIPE@UTILITIES-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MANUAL** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002528** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Manual / Keyed — TC-002528 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002528.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002529** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Manual / Keyed — TC-002529 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002529.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002530** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Manual / Keyed — TC-002530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002530.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002530.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002530.step2.completion.json`
  - **TC-002531** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Manual / Keyed — TC-002531 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002531.step1.auth-only.json` — 5 segments, 120 elements (33 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002531.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002531.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-002531.step3.reversal.json`
  - **TC-002532** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Manual / Keyed — TC-002532 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002532.step1.auth-only.json` — 5 segments, 120 elements (33 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002532.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002532.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002532.step3.timeout-reversal.json`
  - **TC-002533** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Manual / Keyed — TC-002533 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002533.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002533.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002533.step2.completion.json`
  - **TC-002534** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Manual / Keyed — TC-002534 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002534.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002534.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002534.step2.completion.json`
  - **TC-002535** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Manual / Keyed — TC-002535 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002535.step1.auth-only.json` — 6 segments, 97 elements (31 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002535.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002535.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002535.step3.totals.json`
  - **TC-002536** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Manual / Keyed — TC-002536 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002536.step1.auth-only.json` — 6 segments, 57 elements (16 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002536.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002536.step2.totals.json`
  - **TC-002538** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Manual / Keyed — TC-002538 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002538.step1.auth-only.json` — 5 segments, 80 elements (22 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-002538.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-002538.step2.completion.json`
  - **TC-002539** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Manual / Keyed — TC-002539 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002539.json` — 5 segments, 40 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MANUAL@MCC_6051** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MANUAL@MCC_6211** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-AUTH_ONLY-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Authorization Only – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002294** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002294 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002294.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002296** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002296 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002296.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002297** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002297 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002297.json` — 5 segments, 43 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002298** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002298 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002298.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002299** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002299 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002299.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002301** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002301 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002301.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002302** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002302 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002302.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002303** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002303 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002303.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002304** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002304 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002304.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002310** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002310 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002310.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002311** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002311 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002311.json` — 5 segments, 49 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002312** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002312 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002312.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002313** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002313 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002313.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002314** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002314 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002314.json` — 5 segments, 42 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002315** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002315 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002315.json` — 5 segments, 42 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002316** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002316 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002316.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002319** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002319 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002319.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 154` (spec_derived, pNone)
  - **TC-002320** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002320 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002320.step1.purchase.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002320.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002320.step2.reversal.json`
  - **TC-002321** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002321 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002321.step1.purchase.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002321.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002321.step2.timeout-reversal.json`
  - **TC-002322** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002322 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002322.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002322.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-002322.step2.void.json`
  - **TC-002323** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002323 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002323.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002323.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002323.step2.timeout-reversal.json`
  - **TC-002324** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002324 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002324.step1.purchase.json` — 5 segments, 79 elements (25 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002324.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-002324.step2.split-tender.json`
  - **TC-002325** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002325 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002325.step1.purchase.json` — 5 segments, 120 elements (33 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002325.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002325.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-002325.step3.purchase.json`
  - **TC-002326** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002326 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002326.step1.purchase.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002326.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002326.step2.timeout-reversal.json`
  - **TC-002327** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002327 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002327.step1.purchase.json` — 5 segments, 160 elements (44 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002327.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002327.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002327.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002327.step4.timeout-reversal.json`
  - **TC-002328** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002328 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002328.step1.purchase.json` — 6 segments, 94 elements (27 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002328.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002328.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002328.step3.totals.json`
  - **TC-002329** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002329 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002329.step1.purchase.json` — 6 segments, 94 elements (27 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002329.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002329.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002329.step3.totals.json`
  - **TC-002330** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002330 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002330.step1.purchase.json` — 6 segments, 57 elements (16 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002330.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002330.step2.totals.json`
  - **TC-002333** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002333 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002333.json` — 5 segments, 40 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002334** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002334 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002334.json` — 5 segments, 43 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002335** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002335 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002335.json` — 5 segments, 43 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002633** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002633 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002633.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002634** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002634 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002634.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002637** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002637 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-002637 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-002639** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe — TC-002639 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002639.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002430** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002430 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002430.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002432** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002432 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002432.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002433** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002433 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002433.json` — 5 segments, 43 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002434** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002434 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002434.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002435** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002435 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002435.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002437** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002437.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002438** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002438 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002438.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002439** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002439 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002439.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002440** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002440 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002440.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002446** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002446 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002446.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002447** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002447 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002447.json` — 5 segments, 49 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002448** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002448 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002448.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002449** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002449 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002449.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002450** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002450 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002450.json` — 5 segments, 42 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002451** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002451 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002451.json` — 5 segments, 42 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002452** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002452 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002452.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002455** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002455 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002455.json` — 6 segments, 42 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002456** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002456 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002456.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002457** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002457 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002457.step1.purchase.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002457.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002457.step2.reversal.json`
  - **TC-002458** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002458 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002458.step1.purchase.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002458.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002458.step2.timeout-reversal.json`
  - **TC-002459** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002459 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002459.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002459.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-002459.step2.void.json`
  - **TC-002460** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002460 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002460.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002460.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002460.step2.timeout-reversal.json`
  - **TC-002461** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002461.step1.purchase.json` — 5 segments, 79 elements (25 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002461.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-002461.step2.split-tender.json`
  - **TC-002462** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002462.step1.purchase.json` — 5 segments, 120 elements (33 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002462.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002462.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-002462.step3.purchase.json`
  - **TC-002463** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002463 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002463.step1.purchase.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002463.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002463.step2.timeout-reversal.json`
  - **TC-002464** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002464 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002464.step1.purchase.json` — 5 segments, 160 elements (44 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002464.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002464.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002464.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002464.step4.timeout-reversal.json`
  - **TC-002465** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002465 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002465.step1.purchase.json` — 6 segments, 94 elements (27 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002465.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002465.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002465.step3.totals.json`
  - **TC-002466** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002466 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002466.step1.purchase.json` — 6 segments, 94 elements (27 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002466.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002466.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002466.step3.totals.json`
  - **TC-002467** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002467 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002467.step1.purchase.json` — 6 segments, 57 elements (16 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002467.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002467.step2.totals.json`
  - **TC-002470** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002470 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002470.json` — 5 segments, 40 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002471** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002471 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002471.json` — 5 segments, 43 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002472** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002472 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002472.json` — 5 segments, 43 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@MCC_5542** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002641** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002641 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002641.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002642** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002642 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002642.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002645** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002645 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-002645 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-002647** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device — TC-002647 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002647.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002121** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002121 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002121.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002123** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002123 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002123.json` — 6 segments, 55 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002124** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002124 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002124.json` — 6 segments, 55 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002125** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002125 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002125.json` — 6 segments, 55 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002126** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002126 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002126.json` — 6 segments, 55 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002128** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002128 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002128.json` — 6 segments, 55 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002129** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002129 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002129.json` — 6 segments, 55 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002130** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002130 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002130.json` — 6 segments, 55 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002131** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002131 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002131.json` — 6 segments, 55 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002138** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002138 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002138.json` — 6 segments, 55 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002139** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002139 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002139.json` — 6 segments, 58 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002140** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002140 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002140.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002141** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002141 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002141.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002142** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002142 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002142.json` — 6 segments, 54 elements (19 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002143** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002143 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002143.json` — 6 segments, 54 elements (19 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002144** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002144 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002144.json` — 6 segments, 55 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002145** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002145 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002145.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002149** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002149 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002149.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002150** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002150 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002150.step1.purchase.json` — 6 segments, 92 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002150.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002150.step2.reversal.json`
  - **TC-002151** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002151 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002151.step1.purchase.json` — 6 segments, 92 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002151.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002151.step2.timeout-reversal.json`
  - **TC-002152** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002152 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002152.step1.purchase.json` — 6 segments, 92 elements (31 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002152.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-002152.step2.void.json`
  - **TC-002153** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002153 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002153.step1.purchase.json` — 6 segments, 92 elements (31 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002153.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002153.step2.timeout-reversal.json`
  - **TC-002154** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002154 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002154.step1.purchase.json` — 6 segments, 103 elements (35 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002154.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-002154.step2.split-tender.json`
  - **TC-002155** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002155 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002155.step1.purchase.json` — 6 segments, 144 elements (43 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002155.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002155.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-002155.step3.purchase.json`
  - **TC-002156** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002156 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002156.step1.purchase.json` — 6 segments, 92 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002156.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002156.step2.timeout-reversal.json`
  - **TC-002157** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002157 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002157.step1.purchase.json` — 6 segments, 172 elements (49 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002157.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002157.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002157.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002157.step4.timeout-reversal.json`
  - **TC-002158** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002158 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002158.step1.purchase.json` — 7 segments, 106 elements (32 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002158.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002158.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002158.step3.totals.json`
  - **TC-002159** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002159 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002159.step1.purchase.json` — 7 segments, 106 elements (32 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002159.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002159.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002159.step3.totals.json`
  - **TC-002160** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002160 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002160.step1.purchase.json` — 7 segments, 69 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002160.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002160.step2.totals.json`
  - **TC-002163** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002163 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002163.json` — 6 segments, 52 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002164** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002164 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002164.json` — 6 segments, 55 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002165** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002165 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002165.json` — 6 segments, 55 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002685** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002685 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002685.json` — 5 segments, 43 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002689** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002689 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002689.json` — 6 segments, 46 elements (15 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.LocalDateandLocalTime = 00000000000` (deliberate_violation, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone)
  - **TC-002691** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002691 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002691.json` — 6 segments, 48 elements (16 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 088` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@MAIL_ORDER-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@MCC_5542** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002678** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002678 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002678.json` — 6 segments, 55 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002600** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002600 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002600.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002601** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002601 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002601.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002604** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002604 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-002604 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-002606** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002606 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002606.json` — 6 segments, 55 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002680** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip — TC-002680 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002680.json` — 6 segments, 45 elements (15 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACT@UTILITIES-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002169** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002169 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002169.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002171** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002171 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002171.json` — 6 segments, 55 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002172** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002172 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002172.json` — 6 segments, 55 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002173** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002173 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002173.json` — 6 segments, 55 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002174** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002174 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002174.json` — 6 segments, 55 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002176** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002176 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002176.json` — 6 segments, 55 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002177** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002177 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002177.json` — 6 segments, 55 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002178** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002178 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002178.json` — 6 segments, 55 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002179** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002179 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002179.json` — 6 segments, 55 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002185** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002185 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002185.json` — 6 segments, 55 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002186** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002186 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002186.json` — 6 segments, 58 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002187** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002187 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002187.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002188** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002188 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002188.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002189** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002189 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002189.json` — 6 segments, 54 elements (19 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002190** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002190 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002190.json` — 6 segments, 54 elements (19 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002191** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002191 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002191.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002195** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002195 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002195.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002196** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002196 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002196.step1.purchase.json` — 6 segments, 92 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002196.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002196.step2.reversal.json`
  - **TC-002197** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002197 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002197.step1.purchase.json` — 6 segments, 92 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002197.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002197.step2.timeout-reversal.json`
  - **TC-002198** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002198 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002198.step1.purchase.json` — 6 segments, 92 elements (31 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002198.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-002198.step2.void.json`
  - **TC-002199** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002199 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002199.step1.purchase.json` — 6 segments, 92 elements (31 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002199.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002199.step2.timeout-reversal.json`
  - **TC-002200** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002200 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002200.step1.purchase.json` — 6 segments, 103 elements (35 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002200.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-002200.step2.split-tender.json`
  - **TC-002201** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002201 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002201.step1.purchase.json` — 6 segments, 144 elements (43 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002201.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002201.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-002201.step3.purchase.json`
  - **TC-002202** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002202 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002202.step1.purchase.json` — 6 segments, 92 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002202.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002202.step2.timeout-reversal.json`
  - **TC-002203** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002203 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002203.step1.purchase.json` — 6 segments, 172 elements (49 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002203.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002203.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002203.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002203.step4.timeout-reversal.json`
  - **TC-002204** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002204 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002204.step1.purchase.json` — 7 segments, 106 elements (32 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002204.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002204.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002204.step3.totals.json`
  - **TC-002205** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002205 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002205.step1.purchase.json` — 7 segments, 106 elements (32 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002205.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002205.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002205.step3.totals.json`
  - **TC-002206** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002206 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002206.step1.purchase.json` — 7 segments, 69 elements (21 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002206.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002206.step2.totals.json`
  - **TC-002209** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002209 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002209.json` — 6 segments, 52 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002210** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002210 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002210.json` — 6 segments, 55 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002211** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002211 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002211.json` — 6 segments, 55 elements (19 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002692** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002692 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002692.json` — 6 segments, 48 elements (16 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 088` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@MAIL_ORDER-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@MCC_5542** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002679** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002679 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002679.json` — 6 segments, 55 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002684** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002684 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002684.json` — 7 segments, 46 elements (15 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 088` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@PETROLEUM-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002608** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002608 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002608.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002609** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002609 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002609.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002612** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002612 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-002612 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-002614** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip — TC-002614 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002614.json` — 6 segments, 55 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_CONTACTLESS@UTILITIES-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002385** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002385 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002385.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002387** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002387 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002387.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002388** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002388 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002388.json` — 5 segments, 43 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002389** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002389 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002389.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002390** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002390 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002390.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002392** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002392 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002392.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002393** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002393 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002393.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002394** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002394 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002394.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002395** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002395 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002395.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002401** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002401 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002401.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002402** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002402 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002402.json` — 5 segments, 49 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002403** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002403 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002403.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002404** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002404 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002404.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002405** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002405 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002405.json` — 5 segments, 42 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002406** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002406 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002406.json` — 5 segments, 42 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002407** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002407 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002407.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002410** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002410 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002410.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002411** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002411 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002411.step1.purchase.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002411.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002411.step2.reversal.json`
  - **TC-002412** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002412 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002412.step1.purchase.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002412.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002412.step2.timeout-reversal.json`
  - **TC-002413** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002413 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002413.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002413.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-002413.step2.void.json`
  - **TC-002414** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002414 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002414.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002414.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002414.step2.timeout-reversal.json`
  - **TC-002415** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002415 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002415.step1.purchase.json` — 5 segments, 79 elements (25 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002415.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-002415.step2.split-tender.json`
  - **TC-002416** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002416 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002416.step1.purchase.json` — 5 segments, 120 elements (33 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002416.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002416.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-002416.step3.purchase.json`
  - **TC-002417** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002417 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002417.step1.purchase.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002417.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002417.step2.timeout-reversal.json`
  - **TC-002418** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002418 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002418.step1.purchase.json` — 5 segments, 160 elements (44 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002418.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002418.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002418.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002418.step4.timeout-reversal.json`
  - **TC-002419** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002419 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002419.step1.purchase.json` — 6 segments, 94 elements (27 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002419.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002419.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002419.step3.totals.json`
  - **TC-002420** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002420 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002420.step1.purchase.json` — 6 segments, 94 elements (27 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002420.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002420.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002420.step3.totals.json`
  - **TC-002421** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002421.step1.purchase.json` — 6 segments, 57 elements (16 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002421.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002421.step2.totals.json`
  - **TC-002424** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002424 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002424.json` — 5 segments, 40 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002425** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002425 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002425.json` — 5 segments, 43 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002426** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback — TC-002426 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002426.json` — 5 segments, 43 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002215** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002215 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002215.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002217** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002217 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002217.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002218** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002218 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002218.json` — 5 segments, 43 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002219** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002219 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002219.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002220** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002220 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002220.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002222** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002222 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002222.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002223** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002223 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002223.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002224** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002224 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002224.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002225** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002225 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002225.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002232** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002232 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002232.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002233** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002233 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002233.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002234** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002234 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002234.json` — 5 segments, 49 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002235** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002235 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002235.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002236** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002236 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002236.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002237** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002237 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002237.json` — 5 segments, 42 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002238** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002238 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002238.json` — 5 segments, 42 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002239** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002239 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002239.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002242** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002242 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002242.json` — 5 segments, 43 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002243** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002243 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002243.json` — 5 segments, 40 elements (11 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002244** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002244 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002244.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 154` (spec_derived, pNone)
  - **TC-002245** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002245 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002245.step1.purchase.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002245.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002245.step2.reversal.json`
  - **TC-002246** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002246 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002246.step1.purchase.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002246.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002246.step2.timeout-reversal.json`
  - **TC-002247** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002247 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002247.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002247.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-002247.step2.void.json`
  - **TC-002248** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002248 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002248.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002248.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002248.step2.timeout-reversal.json`
  - **TC-002249** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002249 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002249.step1.purchase.json` — 5 segments, 79 elements (25 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002249.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-002249.step2.split-tender.json`
  - **TC-002250** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002250 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002250.step1.purchase.json` — 5 segments, 120 elements (33 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002250.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002250.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-002250.step3.purchase.json`
  - **TC-002251** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002251 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002251.step1.purchase.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002251.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002251.step2.timeout-reversal.json`
  - **TC-002252** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002252 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002252.step1.purchase.json` — 5 segments, 160 elements (44 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002252.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002252.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002252.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002252.step4.timeout-reversal.json`
  - **TC-002253** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002253 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002253.step1.purchase.json` — 6 segments, 94 elements (27 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002253.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002253.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002253.step3.totals.json`
  - **TC-002254** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002254 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002254.step1.purchase.json` — 6 segments, 94 elements (27 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002254.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002254.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002254.step3.totals.json`
  - **TC-002255** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002255 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002255.step1.purchase.json` — 6 segments, 57 elements (16 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002255.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002255.step2.totals.json`
  - **TC-002258** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002258 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002258.json` — 5 segments, 40 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002259** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002259 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002259.json` — 5 segments, 43 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002260** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002260 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002260.json` — 5 segments, 43 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002264** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002264 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002264.json` — 5 segments, 43 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002280** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002280 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002280.json` — 5 segments, 43 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002289** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002289 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002289.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002290** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002290 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002290.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002291** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002291 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002291.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = S080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002292** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002292 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002292.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002293** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002293 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002293.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@GENERAL_RETAIL-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@HOSPITALITY-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@MAIL_ORDER-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@MCC_5542** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@PETROLEUM-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002616** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002616 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002616.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002617** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002617 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002617.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002620** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002620 · `None` · verification `PASS` · review `pending_review`
    - Test data: _Expected test data file for TC-002620 was not found on disk. Re-run Test Case Generation to regenerate test data files._
  - **TC-002622** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002622 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002622.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
  - **TC-002624** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe — TC-002624 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002624.json` — 5 segments, 43 elements (15 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 4080` (spec_derived, pNone); `100.PumpLaneNumber = 01` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@SUPERMARKET-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-MAGSTRIPE@UTILITIES-UNATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002339** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002339 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002339.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002341** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002341 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002341.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002342** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002342 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002342.json` — 5 segments, 43 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002343** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002343 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002343.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002344** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002344 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002344.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002346** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002346 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002346.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002347** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002347 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002347.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002348** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002348 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002348.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002349** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002349 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002349.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002356** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002356 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002356.json` — 5 segments, 43 elements (15 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002357** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002357 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002357.json` — 5 segments, 49 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002358** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002358 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002358.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002359** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002359 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002359.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002360** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002360 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002360.json` — 5 segments, 42 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002361** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002361 · `None` · verification `REJECT` · review `pending_review`
    - Test data: `test_data/TD-TC-002361.json` — 5 segments, 42 elements (14 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002362** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002362 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002362.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002365** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002365 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002365.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002366** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002366 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002366.step1.purchase.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002366.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002366.step2.reversal.json`
  - **TC-002367** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002367 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002367.step1.purchase.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002367.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002367.step2.timeout-reversal.json`
  - **TC-002368** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002368 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002368.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002368.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-002368.step2.void.json`
  - **TC-002369** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002369 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002369.step1.purchase.json` — 5 segments, 80 elements (26 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002369.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002369.step2.timeout-reversal.json`
  - **TC-002370** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002370 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002370.step1.purchase.json` — 5 segments, 79 elements (25 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002370.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-002370.step2.split-tender.json`
  - **TC-002371** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002371 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002371.step1.purchase.json` — 5 segments, 120 elements (33 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002371.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002371.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-002371.step3.purchase.json`
  - **TC-002372** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002372 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002372.step1.purchase.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002372.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002372.step2.timeout-reversal.json`
  - **TC-002373** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002373 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002373.step1.purchase.json` — 5 segments, 160 elements (44 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002373.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002373.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002373.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002373.step4.timeout-reversal.json`
  - **TC-002374** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002374 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002374.step1.purchase.json` — 6 segments, 94 elements (27 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002374.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002374.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002374.step3.totals.json`
  - **TC-002375** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002375 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002375.step1.purchase.json` — 6 segments, 94 elements (27 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002375.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-002375.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-002375.step3.totals.json`
  - **TC-002376** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002376 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002376.step1.purchase.json` — 6 segments, 57 elements (16 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-002376.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002376.step2.totals.json`
  - **TC-002379** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002379 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002379.json` — 5 segments, 40 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002380** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002380 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002380.json` — 5 segments, 43 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002381** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed — TC-002381 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002381.json` — 5 segments, 43 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL@HOSPITALITY-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL@MCC_6051** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL@MCC_6211** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-PURCHASE-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Purchase/Capture – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002579** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Contactless Magnetic Stripe — TC-002579 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002579.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002580** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Contactless Magnetic Stripe — TC-002580 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002580.step1.return.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-002580.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002580.step2.reversal.json`
  - **TC-002581** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Contactless Magnetic Stripe — TC-002581 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002581.step1.return.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-002581.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002581.step2.reversal.json`
  - **TC-002582** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Contactless Magnetic Stripe — TC-002582 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002582.step1.return.json` — 6 segments, 57 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-002582.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002582.step2.totals.json`
  - **TC-002583** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Contactless Magnetic Stripe — TC-002583 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002583.json` — 5 segments, 40 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002595** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-002595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002595.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002596** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-002596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002596.step1.return.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-002596.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002596.step2.reversal.json`
  - **TC-002597** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-002597 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002597.step1.return.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-002597.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002597.step2.reversal.json`
  - **TC-002598** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-002598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002598.step1.return.json` — 6 segments, 57 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-002598.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002598.step2.totals.json`
  - **TC-002599** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Contactless Mobile Commerce Device — TC-002599 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002599.json` — 5 segments, 40 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACT** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002562** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contact Chip — TC-002562 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002562.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002563** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contact Chip — TC-002563 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002563.step1.return.json` — 6 segments, 92 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-002563.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002563.step2.reversal.json`
  - **TC-002564** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contact Chip — TC-002564 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002564.step1.return.json` — 6 segments, 92 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-002564.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002564.step2.reversal.json`
  - **TC-002565** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contact Chip — TC-002565 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002565.step1.return.json` — 7 segments, 69 elements (25 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-002565.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002565.step2.totals.json`
  - **TC-002566** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contact Chip — TC-002566 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002566.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002567** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contact Chip — TC-002567 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002567.json` — 6 segments, 52 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002686** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contact Chip — TC-002686 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002686.json` — 6 segments, 45 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7080` (spec_derived, pNone); `100.SegmentLength = 088` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACT@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACT@MCC_6051** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACT@MCC_6211** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACT@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002683** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contact Chip — TC-002683 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002683.json` — 5 segments, 41 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = AAAAA` (deliberate_violation, pNone); `100.SegmentLength = 128` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACT@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACT@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contact Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACTLESS** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002568** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contactless Chip — TC-002568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002568.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002569** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contactless Chip — TC-002569 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002569.step1.return.json` — 6 segments, 92 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-002569.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002569.step2.reversal.json`
  - **TC-002570** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contactless Chip — TC-002570 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002570.step1.return.json` — 6 segments, 92 elements (27 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-002570.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002570.step2.reversal.json`
  - **TC-002571** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contactless Chip — TC-002571 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002571.step1.return.json` — 7 segments, 69 elements (25 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-002571.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002571.step2.totals.json`
  - **TC-002572** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contactless Chip — TC-002572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002572.json` — 6 segments, 52 elements (17 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002573** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contactless Chip — TC-002573 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002573.json` — 6 segments, 52 elements (17 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002687** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contactless Chip — TC-002687 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002687.json` — 6 segments, 45 elements (14 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7080` (spec_derived, pNone); `100.SegmentLength = 088` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACTLESS@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACTLESS@MCC_6051** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACTLESS@MCC_6211** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACTLESS@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACTLESS@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_CONTACTLESS@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – EMV Contactless Chip (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_FALLBACK** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002590** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Chip Fallback — TC-002590 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002590.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002591** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Chip Fallback — TC-002591 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002591.step1.return.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-002591.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002591.step2.reversal.json`
  - **TC-002592** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Chip Fallback — TC-002592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002592.step1.return.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-002592.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002592.step2.reversal.json`
  - **TC-002593** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Chip Fallback — TC-002593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002593.step1.return.json` — 6 segments, 57 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-002593.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002593.step2.totals.json`
  - **TC-002594** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Chip Fallback — TC-002594 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002594.json` — 5 segments, 40 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_FALLBACK@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_FALLBACK@MCC_6051** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_FALLBACK@MCC_6211** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_FALLBACK@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_FALLBACK@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-EMV_FALLBACK@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Chip Fallback (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-MAGSTRIPE** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002574** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Magnetic Stripe — TC-002574 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002574.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
  - **TC-002575** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Magnetic Stripe — TC-002575 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002575.step1.return.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-002575.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002575.step2.reversal.json`
  - **TC-002576** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Magnetic Stripe — TC-002576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002576.step1.return.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-002576.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002576.step2.reversal.json`
  - **TC-002577** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Magnetic Stripe — TC-002577 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002577.step1.return.json` — 6 segments, 57 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 126` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-002577.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002577.step2.totals.json`
  - **TC-002578** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Magnetic Stripe — TC-002578 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002578.json` — 5 segments, 40 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7080` (spec_derived, pNone); `100.SegmentLength = 126` (spec_derived, pNone)
- **TS-ATL105-FLEET-MASTERCARD-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-MANUAL** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-002584** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Manual / Keyed — TC-002584 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002584.json` — 5 segments, 40 elements (12 provisional, 1 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002585** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Manual / Keyed — TC-002585 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002585.step1.return.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-002585.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002585.step2.reversal.json`
  - **TC-002586** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Manual / Keyed — TC-002586 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002586.step1.return.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-002586.step1.return.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-002586.step2.reversal.json`
  - **TC-002587** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Manual / Keyed — TC-002587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002587.step1.return.json` — 6 segments, 57 elements (20 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-002587.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-002587.step2.totals.json`
  - **TC-002588** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Manual / Keyed — TC-002588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002588.json` — 5 segments, 40 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7080` (spec_derived, pNone); `100.SegmentLength = 110` (spec_derived, pNone)
  - **TC-002589** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Manual / Keyed — TC-002589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-002589.step1.return.json` — 5 segments, 80 elements (22 provisional, 2 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 110` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-002589.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-002589.step2.void-return.json`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-MANUAL@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-MANUAL@MCC_6051** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-MANUAL@MCC_6211** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-MANUAL@PETROLEUM-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-MANUAL@SUPERMARKET-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-FLEET-MASTERCARD-RETURN-MANUAL@UTILITIES-ATTENDED** — BUYPASS ATL105 MasterCard Fleet Merchandise Return – Manual / Keyed (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

## 6. Orphans and unresolved links

**Test cases whose test data file did not resolve:**
- `TC-002604`
- `TC-002612`
- `TC-002620`
- `TC-002637`
- `TC-002645`

## 7. Caveats and known limitations

- Scenario.requirement_id (singular) is anchor-only, kept for backward compatibility. Where a scenario carries requirement_ids (plural — generator.py::build_positive_scenarios, Phase 2 of the traceability fix), it is counted against EVERY covered requirement, not just the anchor; row-level traceability_note flags whether a scenario is 'multi_requirement' or (for legacy/unpopulated data) still 'anchor_only'.
- Coverage is measured against the artifact universe this pipeline extracted, not independently against the source specification.
- Test data marked provisional is a platform default awaiting the client's real value.
- Elements with dataSource == TODO_CLIENT_VALUE have no documented character type or valid values in the spec and were deliberately left blank, awaiting the client's value.
- Element counts reflect the QE-shaped OUTPUT (test_generation/qe_shaped_test_data.py) — composite/merged/repeating field folding collapses several spec fields into one output key, so counts here are LOWER than the raw spec field count composer.py originally filled.
- A requirement's trace_status and coverage figures combine its request-side and response-side chains — each scenario entry carries chain_side ('request' or 'response'). A requirement with ONLY response-side coverage can now reach FULLY_TRACED, which was not possible before response-side scenario mapping existed; this can move requirement_coverage_percent / full_chain_coverage_percent upward relative to a request-side-only count.
- Response-side scenario mapping does not apply to business-model builds: every business scenario is composed into its own request test case(s).
