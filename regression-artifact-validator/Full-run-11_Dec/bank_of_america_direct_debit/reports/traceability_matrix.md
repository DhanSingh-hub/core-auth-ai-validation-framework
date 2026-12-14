# Traceability Matrix — Business Requirement -> Test Scenario -> Test Case -> Test Data

**Specification:** BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5.pdf · Spec ID `ATL105` · Version `2026-5`
**Build:** `full-atl105-12b5aadd15` · Filter `full-atl105` · Selection `{"network": ["BANK_OF_AMERICA_DIRECT"], "platform": ["BUYPASS"], "program": ["DEBIT"], "spec": ["ATL105"]}`
**Review status as of:** 2026-12-10T13:24:42.317296+00:00 (approval ledger; regenerate with `business_model/cli.py --report <build>`)
**Generated:** 2026-12-10T13:24:43.653004+00:00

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
| Total scenarios / test cases | 87 / 183 |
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
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014552 |  | PASS | test_data/TD-TC-014552.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014553 |  | PASS | test_data/TD-TC-014553.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014554 |  | PASS | test_data/TD-TC-014554.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014555 |  | PASS | test_data/TD-TC-014555.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014556 |  | PASS | step 1: test_data/TD-TC-014556.step1.auth-only.json; step 2: test_data/TD-TC-014556.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014557 |  | PASS | step 1: test_data/TD-TC-014557.step1.auth-only.json; step 2: test_data/TD-TC-014557.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014558 |  | PASS | step 1: test_data/TD-TC-014558.step1.auth-only.json; step 2: test_data/TD-TC-014558.step2.completion.json; step 3: test_data/TD-TC-014558.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014559 |  | PASS | step 1: test_data/TD-TC-014559.step1.auth-only.json; step 2: test_data/TD-TC-014559.step2.completion.json; step 3: test_data/TD-TC-014559.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014560 |  | PASS | step 1: test_data/TD-TC-014560.step1.auth-only.json; step 2: test_data/TD-TC-014560.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014561 |  | PASS | step 1: test_data/TD-TC-014561.step1.auth-only.json; step 2: test_data/TD-TC-014561.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014562 |  | PASS | step 1: test_data/TD-TC-014562.step1.auth-only.json; step 2: test_data/TD-TC-014562.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014563 |  | PASS | step 1: test_data/TD-TC-014563.step1.auth-only.json; step 2: test_data/TD-TC-014563.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014564 |  | PASS | step 1: test_data/TD-TC-014564.step1.auth-only.json; step 2: test_data/TD-TC-014564.step2.cancellation.json; step 3: test_data/TD-TC-014564.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014565 |  | PASS | step 1: test_data/TD-TC-014565.step1.auth-only.json; step 2: test_data/TD-TC-014565.step2.cancellation.json; step 3: test_data/TD-TC-014565.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014566 |  | PASS | step 1: test_data/TD-TC-014566.step1.auth-only.json; step 2: test_data/TD-TC-014566.step2.completion.json; step 3: test_data/TD-TC-014566.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014567 |  | PASS | step 1: test_data/TD-TC-014567.step1.auth-only.json; step 2: test_data/TD-TC-014567.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014568 |  | PASS | step 1: test_data/TD-TC-014568.step1.auth-only.json; step 2: test_data/TD-TC-014568.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014569 |  | PASS | test_data/TD-TC-014569.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014570 |  | PASS | test_data/TD-TC-014570.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014571 |  | PASS | test_data/TD-TC-014571.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014572 |  | PASS | test_data/TD-TC-014572.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014573 |  | PASS | test_data/TD-TC-014573.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014574 |  | PASS | step 1: test_data/TD-TC-014574.step1.auth-only.json; step 2: test_data/TD-TC-014574.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014575 |  | PASS | step 1: test_data/TD-TC-014575.step1.auth-only.json; step 2: test_data/TD-TC-014575.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014576 |  | PASS | step 1: test_data/TD-TC-014576.step1.auth-only.json; step 2: test_data/TD-TC-014576.step2.completion.json; step 3: test_data/TD-TC-014576.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014577 |  | PASS | step 1: test_data/TD-TC-014577.step1.auth-only.json; step 2: test_data/TD-TC-014577.step2.completion.json; step 3: test_data/TD-TC-014577.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014578 |  | PASS | step 1: test_data/TD-TC-014578.step1.auth-only.json; step 2: test_data/TD-TC-014578.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014579 |  | PASS | step 1: test_data/TD-TC-014579.step1.auth-only.json; step 2: test_data/TD-TC-014579.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014580 |  | PASS | step 1: test_data/TD-TC-014580.step1.auth-only.json; step 2: test_data/TD-TC-014580.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014581 |  | PASS | step 1: test_data/TD-TC-014581.step1.auth-only.json; step 2: test_data/TD-TC-014581.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014582 |  | PASS | step 1: test_data/TD-TC-014582.step1.auth-only.json; step 2: test_data/TD-TC-014582.step2.cancellation.json; step 3: test_data/TD-TC-014582.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014583 |  | PASS | step 1: test_data/TD-TC-014583.step1.auth-only.json; step 2: test_data/TD-TC-014583.step2.cancellation.json; step 3: test_data/TD-TC-014583.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014584 |  | PASS | step 1: test_data/TD-TC-014584.step1.auth-only.json; step 2: test_data/TD-TC-014584.step2.completion.json; step 3: test_data/TD-TC-014584.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014585 |  | PASS | step 1: test_data/TD-TC-014585.step1.auth-only.json; step 2: test_data/TD-TC-014585.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014586 |  | PASS | step 1: test_data/TD-TC-014586.step1.auth-only.json; step 2: test_data/TD-TC-014586.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014587 |  | PASS | test_data/TD-TC-014587.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE | business_scenario | request | TC-014624 |  | PASS | test_data/TD-TC-014624.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014534 |  | PASS | test_data/TD-TC-014534.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014535 |  | PASS | test_data/TD-TC-014535.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014536 |  | PASS | test_data/TD-TC-014536.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014537 |  | PASS | test_data/TD-TC-014537.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014538 |  | PASS | step 1: test_data/TD-TC-014538.step1.auth-only.json; step 2: test_data/TD-TC-014538.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014539 |  | PASS | step 1: test_data/TD-TC-014539.step1.auth-only.json; step 2: test_data/TD-TC-014539.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014540 |  | PASS | step 1: test_data/TD-TC-014540.step1.auth-only.json; step 2: test_data/TD-TC-014540.step2.completion.json; step 3: test_data/TD-TC-014540.step3.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014541 |  | PASS | step 1: test_data/TD-TC-014541.step1.auth-only.json; step 2: test_data/TD-TC-014541.step2.completion.json; step 3: test_data/TD-TC-014541.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014542 |  | PASS | step 1: test_data/TD-TC-014542.step1.auth-only.json; step 2: test_data/TD-TC-014542.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014543 |  | PASS | step 1: test_data/TD-TC-014543.step1.auth-only.json; step 2: test_data/TD-TC-014543.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014544 |  | PASS | step 1: test_data/TD-TC-014544.step1.auth-only.json; step 2: test_data/TD-TC-014544.step2.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014545 |  | PASS | step 1: test_data/TD-TC-014545.step1.auth-only.json; step 2: test_data/TD-TC-014545.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014546 |  | PASS | step 1: test_data/TD-TC-014546.step1.auth-only.json; step 2: test_data/TD-TC-014546.step2.cancellation.json; step 3: test_data/TD-TC-014546.step3.cancellation.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014547 |  | PASS | step 1: test_data/TD-TC-014547.step1.auth-only.json; step 2: test_data/TD-TC-014547.step2.cancellation.json; step 3: test_data/TD-TC-014547.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014548 |  | PASS | step 1: test_data/TD-TC-014548.step1.auth-only.json; step 2: test_data/TD-TC-014548.step2.completion.json; step 3: test_data/TD-TC-014548.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014549 |  | PASS | step 1: test_data/TD-TC-014549.step1.auth-only.json; step 2: test_data/TD-TC-014549.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014550 |  | PASS | step 1: test_data/TD-TC-014550.step1.auth-only.json; step 2: test_data/TD-TC-014550.step2.completion.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014626 |  | PASS | test_data/TD-TC-014626.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE | business_scenario | request | TC-014627 |  | PASS | test_data/TD-TC-014627.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014614 |  | PASS | test_data/TD-TC-014614.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014615 |  | PASS | test_data/TD-TC-014615.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014616 |  | PASS | test_data/TD-TC-014616.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014617 |  | PASS | step 1: test_data/TD-TC-014617.step1.balance-inquiry.json; step 2: test_data/TD-TC-014617.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014618 |  | PASS | test_data/TD-TC-014618.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-014619 |  | PASS | test_data/TD-TC-014619.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-014620 |  | PASS | test_data/TD-TC-014620.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-014621 |  | PASS | test_data/TD-TC-014621.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-014622 |  | PASS | step 1: test_data/TD-TC-014622.step1.balance-inquiry.json; step 2: test_data/TD-TC-014622.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE | business_scenario | request | TC-014623 |  | PASS | test_data/TD-TC-014623.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-014609 |  | PASS | test_data/TD-TC-014609.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-014610 |  | PASS | test_data/TD-TC-014610.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-014611 |  | PASS | test_data/TD-TC-014611.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-MAGSTRIPE | business_scenario | request | TC-014612 |  | PASS | step 1: test_data/TD-TC-014612.step1.balance-inquiry.json; step 2: test_data/TD-TC-014612.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014455 |  | PASS | test_data/TD-TC-014455.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014456 |  | PASS | test_data/TD-TC-014456.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014457 |  | PASS | test_data/TD-TC-014457.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014459 |  | PASS | test_data/TD-TC-014459.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014460 |  | PASS | test_data/TD-TC-014460.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014461 |  | PASS | test_data/TD-TC-014461.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014462 |  | PASS | test_data/TD-TC-014462.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014463 |  | PASS | test_data/TD-TC-014463.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014465 |  | PASS | test_data/TD-TC-014465.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014466 |  | PASS | test_data/TD-TC-014466.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014473 |  | PASS | test_data/TD-TC-014473.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014474 |  | PASS | test_data/TD-TC-014474.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014475 |  | PASS | test_data/TD-TC-014475.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014476 |  | PASS | test_data/TD-TC-014476.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014477 |  | PASS | step 1: test_data/TD-TC-014477.step1.purchase.json; step 2: test_data/TD-TC-014477.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014478 |  | PASS | step 1: test_data/TD-TC-014478.step1.purchase.json; step 2: test_data/TD-TC-014478.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014479 |  | PASS | step 1: test_data/TD-TC-014479.step1.purchase.json; step 2: test_data/TD-TC-014479.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014480 |  | PASS | step 1: test_data/TD-TC-014480.step1.purchase.json; step 2: test_data/TD-TC-014480.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014481 |  | PASS | step 1: test_data/TD-TC-014481.step1.purchase.json; step 2: test_data/TD-TC-014481.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014482 |  | PASS | step 1: test_data/TD-TC-014482.step1.purchase.json; step 2: test_data/TD-TC-014482.step2.timeout-reversal.json; step 3: test_data/TD-TC-014482.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014483 |  | PASS | step 1: test_data/TD-TC-014483.step1.purchase.json; step 2: test_data/TD-TC-014483.step2.timeout-reversal.json; step 3: test_data/TD-TC-014483.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014484 |  | PASS | step 1: test_data/TD-TC-014484.step1.purchase.json; step 2: test_data/TD-TC-014484.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014485 |  | PASS | step 1: test_data/TD-TC-014485.step1.purchase.json; step 2: test_data/TD-TC-014485.step2.timeout-reversal.json; step 3: test_data/TD-TC-014485.step3.timeout-reversal.json; step 4: test_data/TD-TC-014485.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014486 |  | PASS | step 1: test_data/TD-TC-014486.step1.purchase.json; step 2: test_data/TD-TC-014486.step2.reversal.json; step 3: test_data/TD-TC-014486.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014487 |  | PASS | step 1: test_data/TD-TC-014487.step1.purchase.json; step 2: test_data/TD-TC-014487.step2.timeout-reversal.json; step 3: test_data/TD-TC-014487.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014488 |  | PASS | step 1: test_data/TD-TC-014488.step1.purchase.json; step 2: test_data/TD-TC-014488.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014490 |  | PASS | test_data/TD-TC-014490.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014491 |  | PASS | test_data/TD-TC-014491.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014493 |  | PASS | test_data/TD-TC-014493.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014494 |  | PASS | test_data/TD-TC-014494.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014495 |  | PASS | test_data/TD-TC-014495.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014496 |  | PASS | test_data/TD-TC-014496.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014498 |  | PASS | test_data/TD-TC-014498.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014499 |  | PASS | test_data/TD-TC-014499.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014500 |  | PASS | test_data/TD-TC-014500.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014501 |  | PASS | test_data/TD-TC-014501.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014502 |  | PASS | test_data/TD-TC-014502.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014504 |  | PASS | test_data/TD-TC-014504.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014505 |  | PASS | test_data/TD-TC-014505.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014512 |  | PASS | test_data/TD-TC-014512.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014513 |  | PASS | test_data/TD-TC-014513.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014514 |  | PASS | test_data/TD-TC-014514.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014515 |  | PASS | test_data/TD-TC-014515.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014516 |  | PASS | test_data/TD-TC-014516.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014517 |  | PASS | step 1: test_data/TD-TC-014517.step1.purchase.json; step 2: test_data/TD-TC-014517.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014518 |  | PASS | step 1: test_data/TD-TC-014518.step1.purchase.json; step 2: test_data/TD-TC-014518.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014519 |  | PASS | step 1: test_data/TD-TC-014519.step1.purchase.json; step 2: test_data/TD-TC-014519.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014520 |  | PASS | step 1: test_data/TD-TC-014520.step1.purchase.json; step 2: test_data/TD-TC-014520.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014521 |  | PASS | step 1: test_data/TD-TC-014521.step1.purchase.json; step 2: test_data/TD-TC-014521.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014522 |  | PASS | step 1: test_data/TD-TC-014522.step1.purchase.json; step 2: test_data/TD-TC-014522.step2.timeout-reversal.json; step 3: test_data/TD-TC-014522.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014523 |  | PASS | step 1: test_data/TD-TC-014523.step1.purchase.json; step 2: test_data/TD-TC-014523.step2.timeout-reversal.json; step 3: test_data/TD-TC-014523.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014524 |  | PASS | step 1: test_data/TD-TC-014524.step1.purchase.json; step 2: test_data/TD-TC-014524.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014525 |  | PASS | step 1: test_data/TD-TC-014525.step1.purchase.json; step 2: test_data/TD-TC-014525.step2.timeout-reversal.json; step 3: test_data/TD-TC-014525.step3.timeout-reversal.json; step 4: test_data/TD-TC-014525.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014526 |  | PASS | step 1: test_data/TD-TC-014526.step1.purchase.json; step 2: test_data/TD-TC-014526.step2.reversal.json; step 3: test_data/TD-TC-014526.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014527 |  | PASS | step 1: test_data/TD-TC-014527.step1.purchase.json; step 2: test_data/TD-TC-014527.step2.timeout-reversal.json; step 3: test_data/TD-TC-014527.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014528 |  | PASS | step 1: test_data/TD-TC-014528.step1.purchase.json; step 2: test_data/TD-TC-014528.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014530 |  | PASS | test_data/TD-TC-014530.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014531 |  | PASS | test_data/TD-TC-014531.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE | business_scenario | request | TC-014533 |  | PASS | test_data/TD-TC-014533.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014410 |  | PASS | test_data/TD-TC-014410.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014411 |  | PASS | test_data/TD-TC-014411.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014412 |  | PASS | test_data/TD-TC-014412.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014414 |  | PASS | test_data/TD-TC-014414.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014415 |  | PASS | test_data/TD-TC-014415.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014416 |  | PASS | test_data/TD-TC-014416.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014417 |  | PASS | test_data/TD-TC-014417.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014418 |  | PASS | test_data/TD-TC-014418.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014420 |  | PASS | test_data/TD-TC-014420.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014421 |  | PASS | test_data/TD-TC-014421.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014428 |  | PASS | test_data/TD-TC-014428.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014429 |  | PASS | test_data/TD-TC-014429.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014430 |  | PASS | test_data/TD-TC-014430.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014431 |  | PASS | test_data/TD-TC-014431.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014432 |  | PASS | test_data/TD-TC-014432.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014433 |  | PASS | test_data/TD-TC-014433.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014434 |  | PASS | test_data/TD-TC-014434.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014435 |  | PASS | step 1: test_data/TD-TC-014435.step1.purchase.json; step 2: test_data/TD-TC-014435.step2.reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014436 |  | PASS | step 1: test_data/TD-TC-014436.step1.purchase.json; step 2: test_data/TD-TC-014436.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014437 |  | PASS | step 1: test_data/TD-TC-014437.step1.purchase.json; step 2: test_data/TD-TC-014437.step2.void.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014438 |  | PASS | step 1: test_data/TD-TC-014438.step1.purchase.json; step 2: test_data/TD-TC-014438.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014439 |  | PASS | step 1: test_data/TD-TC-014439.step1.purchase.json; step 2: test_data/TD-TC-014439.step2.split-tender.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014440 |  | PASS | step 1: test_data/TD-TC-014440.step1.purchase.json; step 2: test_data/TD-TC-014440.step2.timeout-reversal.json; step 3: test_data/TD-TC-014440.step3.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014441 |  | PASS | step 1: test_data/TD-TC-014441.step1.purchase.json; step 2: test_data/TD-TC-014441.step2.timeout-reversal.json; step 3: test_data/TD-TC-014441.step3.purchase.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014442 |  | PASS | step 1: test_data/TD-TC-014442.step1.purchase.json; step 2: test_data/TD-TC-014442.step2.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014443 |  | PASS | step 1: test_data/TD-TC-014443.step1.purchase.json; step 2: test_data/TD-TC-014443.step2.timeout-reversal.json; step 3: test_data/TD-TC-014443.step3.timeout-reversal.json; step 4: test_data/TD-TC-014443.step4.timeout-reversal.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014444 |  | PASS | step 1: test_data/TD-TC-014444.step1.purchase.json; step 2: test_data/TD-TC-014444.step2.reversal.json; step 3: test_data/TD-TC-014444.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014445 |  | PASS | step 1: test_data/TD-TC-014445.step1.purchase.json; step 2: test_data/TD-TC-014445.step2.timeout-reversal.json; step 3: test_data/TD-TC-014445.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014446 |  | PASS | step 1: test_data/TD-TC-014446.step1.purchase.json; step 2: test_data/TD-TC-014446.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014449 |  | PASS | test_data/TD-TC-014449.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014451 |  | PASS | test_data/TD-TC-014451.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014452 |  | PASS | test_data/TD-TC-014452.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014453 |  | PASS | test_data/TD-TC-014453.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE | business_scenario | request | TC-014454 |  | PASS | test_data/TD-TC-014454.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@MCC_5542 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014595 |  | PASS | test_data/TD-TC-014595.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014596 |  | PASS | test_data/TD-TC-014596.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014597 |  | PASS | test_data/TD-TC-014597.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014598 |  | PASS | step 1: test_data/TD-TC-014598.step1.return.json; step 2: test_data/TD-TC-014598.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014599 |  | PASS | step 1: test_data/TD-TC-014599.step1.return.json; step 2: test_data/TD-TC-014599.step2.void-return.json; step 3: test_data/TD-TC-014599.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014600 |  | PASS | step 1: test_data/TD-TC-014600.step1.return.json; step 2: test_data/TD-TC-014600.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE | business_scenario | request | TC-014601 |  | PASS | test_data/TD-TC-014601.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014602 |  | PASS | test_data/TD-TC-014602.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014603 |  | PASS | test_data/TD-TC-014603.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014604 |  | PASS | test_data/TD-TC-014604.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014605 |  | PASS | step 1: test_data/TD-TC-014605.step1.return.json; step 2: test_data/TD-TC-014605.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014606 |  | PASS | step 1: test_data/TD-TC-014606.step1.return.json; step 2: test_data/TD-TC-014606.step2.void-return.json; step 3: test_data/TD-TC-014606.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014607 |  | PASS | step 1: test_data/TD-TC-014607.step1.return.json; step 2: test_data/TD-TC-014607.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MOBILE | business_scenario | request | TC-014608 |  | PASS | test_data/TD-TC-014608.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MOBILE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MOBILE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-014588 |  | PASS | test_data/TD-TC-014588.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-014589 |  | PASS | test_data/TD-TC-014589.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-014590 |  | PASS | test_data/TD-TC-014590.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-014591 |  | PASS | step 1: test_data/TD-TC-014591.step1.return.json; step 2: test_data/TD-TC-014591.step2.void-return.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-014592 |  | PASS | step 1: test_data/TD-TC-014592.step1.return.json; step 2: test_data/TD-TC-014592.step2.void-return.json; step 3: test_data/TD-TC-014592.step3.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE | business_scenario | request | TC-014593 |  | PASS | step 1: test_data/TD-TC-014593.step1.return.json; step 2: test_data/TD-TC-014593.step2.totals.json | FULLY_TRACED | dev_approved / dev_approved / pending_sme |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@MCC_6051 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@MCC_6211 | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |
| BR-28D35C3D | BUYPASS ATL105 Bank of America Direct Debit | TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED | business_scenario | request |  |  |  |  | FULLY_TRACED | dev_approved / dev_approved / — |

## 5. Requirement detail

### BR-28D35C3D — FULLY_TRACED · review `dev_approved`
> BUYPASS ATL105 Bank of America Direct Debit
Segment `UNMAPPED` · Source page 512 · Derivation `business_requirement`

- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014552** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-014552 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014552.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014553** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-014553 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014553.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014554** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-014554 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014554.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014555** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-014555 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014555.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014556** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-014556 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014556.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014556.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014556.step2.cancellation.json`
  - **TC-014557** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-014557 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014557.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014557.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014557.step2.completion.json`
  - **TC-014558** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-014558 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014558.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014558.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014558.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-014558.step3.reversal.json`
  - **TC-014559** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-014559 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014559.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014559.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014559.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014559.step3.timeout-reversal.json`
  - **TC-014560** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-014560 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014560.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014560.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014560.step2.completion.json`
  - **TC-014561** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-014561 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014561.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014561.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014561.step2.completion.json`
  - **TC-014562** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-014562 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014562.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014562.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014562.step2.cancellation.json`
  - **TC-014563** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-014563 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014563.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014563.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-014563.step2.split-tender.json`
  - **TC-014564** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-014564 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014564.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014564.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014564.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-014564.step3.cancellation.json`
  - **TC-014565** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-014565 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014565.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014565.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014565.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014565.step3.totals.json`
  - **TC-014566** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-014566 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014566.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014566.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014566.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014566.step3.totals.json`
  - **TC-014567** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-014567 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014567.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014567.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014567.step2.totals.json`
  - **TC-014568** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-014568 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014568.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014568.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014568.step2.completion.json`
  - **TC-014569** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe — TC-014569 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014569.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014570** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-014570 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014570.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014571** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-014571 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014571.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014572** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-014572 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014572.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014573** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-014573 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014573.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014574** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-014574 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014574.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014574.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014574.step2.cancellation.json`
  - **TC-014575** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-014575 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014575.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014575.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014575.step2.completion.json`
  - **TC-014576** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-014576 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014576.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014576.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014576.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-014576.step3.reversal.json`
  - **TC-014577** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-014577 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014577.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014577.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014577.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014577.step3.timeout-reversal.json`
  - **TC-014578** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-014578 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014578.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014578.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014578.step2.completion.json`
  - **TC-014579** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-014579 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014579.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014579.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014579.step2.completion.json`
  - **TC-014580** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-014580 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014580.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014580.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014580.step2.cancellation.json`
  - **TC-014581** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-014581 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014581.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014581.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-014581.step2.split-tender.json`
  - **TC-014582** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-014582 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014582.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014582.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014582.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-014582.step3.cancellation.json`
  - **TC-014583** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-014583 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014583.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014583.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014583.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014583.step3.totals.json`
  - **TC-014584** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-014584 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014584.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014584.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014584.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014584.step3.totals.json`
  - **TC-014585** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-014585 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014585.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014585.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014585.step2.totals.json`
  - **TC-014586** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-014586 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014586.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014586.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014586.step2.completion.json`
  - **TC-014587** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-014587 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014587.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014624** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device — TC-014624 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014624.json` — 3 segments, 21 elements (8 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = ` (deliberate_violation, pNone); `100.SegmentLength = 141` (spec_derived, pNone)
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014534** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe — TC-014534 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014534.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014535** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe — TC-014535 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014535.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014536** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe — TC-014536 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014536.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014537** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe — TC-014537 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014537.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014538** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe — TC-014538 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014538.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014538.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014538.step2.cancellation.json`
  - **TC-014539** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe — TC-014539 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014539.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014539.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014539.step2.completion.json`
  - **TC-014540** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe — TC-014540 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014540.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014540.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014540.step2.completion.json`
    - Step 3 (reversal, Purchase Reversal): `test_data/TD-TC-014540.step3.reversal.json`
  - **TC-014541** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe — TC-014541 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014541.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014541.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014541.step2.completion.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014541.step3.timeout-reversal.json`
  - **TC-014542** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe — TC-014542 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014542.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014542.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014542.step2.completion.json`
  - **TC-014543** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe — TC-014543 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014543.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014543.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014543.step2.completion.json`
  - **TC-014544** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe — TC-014544 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014544.step1.auth-only.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014544.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014544.step2.cancellation.json`
  - **TC-014545** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe — TC-014545 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014545.step1.auth-only.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014545.step1.auth-only.json`
    - Step 2 (split_tender, Authorization Only): `test_data/TD-TC-014545.step2.split-tender.json`
  - **TC-014546** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe — TC-014546 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014546.step1.auth-only.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014546.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014546.step2.cancellation.json`
    - Step 3 (cancellation, Cancellation): `test_data/TD-TC-014546.step3.cancellation.json`
  - **TC-014547** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe — TC-014547 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014547.step1.auth-only.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014547.step1.auth-only.json`
    - Step 2 (cancellation, Cancellation): `test_data/TD-TC-014547.step2.cancellation.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014547.step3.totals.json`
  - **TC-014548** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe — TC-014548 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014548.step1.auth-only.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014548.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014548.step2.completion.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014548.step3.totals.json`
  - **TC-014549** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe — TC-014549 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014549.step1.auth-only.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014549.step1.auth-only.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014549.step2.totals.json`
  - **TC-014550** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe — TC-014550 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014550.step1.auth-only.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (auth_only, Authorization Only): `test_data/TD-TC-014550.step1.auth-only.json`
    - Step 2 (completion, Purchase/Capture): `test_data/TD-TC-014550.step2.completion.json`
  - **TC-014626** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe — TC-014626 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014626.json` — 3 segments, 21 elements (8 provisional, 2 awaiting client value)
    - Key values: `100.AccountNumber = AAAAAAAAAAAAAAAAAAAAAAAAA` (deliberate_violation, pNone); `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone)
  - **TC-014627** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe — TC-014627 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014627.json` — 3 segments, 21 elements (8 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 3011` (spec_derived, pNone); `100.SegmentLength = 132` (spec_derived, pNone)
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-AUTH_ONLY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Authorization Only – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014614** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Magnetic Stripe — TC-014614 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014614.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014615** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Magnetic Stripe — TC-014615 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014615.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014616** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Magnetic Stripe — TC-014616 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014616.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014617** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Magnetic Stripe — TC-014617 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014617.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-014617.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014617.step2.totals.json`
  - **TC-014618** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Magnetic Stripe — TC-014618 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014618.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014619** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-014619 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014619.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014620** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-014620 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014620.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014621** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-014621 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014621.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014622** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-014622 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014622.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-014622.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014622.step2.totals.json`
  - **TC-014623** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Mobile Commerce Device — TC-014623 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014623.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-MAGSTRIPE** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014609** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Magnetic Stripe — TC-014609 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014609.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E011` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014610** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Magnetic Stripe — TC-014610 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014610.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E012` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014611** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Magnetic Stripe — TC-014611 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014611.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = E013` (spec_derived, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
  - **TC-014612** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Magnetic Stripe — TC-014612 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014612.step1.balance-inquiry.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 162` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone); `111.SegmentLength = 026` (spec_derived, pNone)
    - Step 1 (balance_inquiry, Balance Inquiry): `test_data/TD-TC-014612.step1.balance-inquiry.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014612.step2.totals.json`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-BALANCE_INQUIRY-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Balance Inquiry – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014455** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014455 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014455.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014456** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014456 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014456.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014457** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014457 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014457.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014459** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014459 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014459.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014460** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014460 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014460.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014461** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014461 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014461.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014462** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014462 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014462.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014463** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014463 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014463.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014465** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014465 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014465.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014466** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014466 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014466.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014473** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014473 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014473.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014474** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014474 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014474.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014475** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014475 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014475.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014476** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014476 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014476.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014477** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014477 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014477.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014477.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-014477.step2.reversal.json`
  - **TC-014478** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014478 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014478.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014478.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014478.step2.timeout-reversal.json`
  - **TC-014479** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014479 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014479.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014479.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-014479.step2.void.json`
  - **TC-014480** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014480 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014480.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014480.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014480.step2.timeout-reversal.json`
  - **TC-014481** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014481 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014481.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014481.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-014481.step2.split-tender.json`
  - **TC-014482** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014482 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014482.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014482.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014482.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014482.step3.timeout-reversal.json`
  - **TC-014483** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014483 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014483.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014483.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014483.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-014483.step3.purchase.json`
  - **TC-014484** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014484 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014484.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014484.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014484.step2.timeout-reversal.json`
  - **TC-014485** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014485 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014485.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014485.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014485.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014485.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014485.step4.timeout-reversal.json`
  - **TC-014486** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014486 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014486.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014486.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-014486.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014486.step3.totals.json`
  - **TC-014487** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014487 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014487.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014487.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014487.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014487.step3.totals.json`
  - **TC-014488** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014488 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014488.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014488.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014488.step2.totals.json`
  - **TC-014490** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014490 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014490.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014491** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014491 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014491.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014493** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe — TC-014493 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014493.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014494** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014494 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014494.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014495** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014495 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014495.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014496** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014496 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014496.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014498** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014498 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014498.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014499** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014499 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014499.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014500** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014500 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014500.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014501** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014501 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014501.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014502** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014502 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014502.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014504** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014504 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014504.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014505** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014505 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014505.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014512** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014512 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014512.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014513** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014513 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014513.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014514** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014514 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014514.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014515** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014515 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014515.json` — 4 segments, 29 elements (12 provisional, 4 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014516** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014516 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014516.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014517** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014517 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014517.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014517.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-014517.step2.reversal.json`
  - **TC-014518** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014518 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014518.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014518.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014518.step2.timeout-reversal.json`
  - **TC-014519** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014519 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014519.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014519.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-014519.step2.void.json`
  - **TC-014520** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014520 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014520.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014520.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014520.step2.timeout-reversal.json`
  - **TC-014521** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014521 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014521.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014521.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-014521.step2.split-tender.json`
  - **TC-014522** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014522 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014522.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014522.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014522.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014522.step3.timeout-reversal.json`
  - **TC-014523** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014523 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014523.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014523.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014523.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-014523.step3.purchase.json`
  - **TC-014524** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014524 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014524.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014524.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014524.step2.timeout-reversal.json`
  - **TC-014525** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014525 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014525.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014525.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014525.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014525.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014525.step4.timeout-reversal.json`
  - **TC-014526** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014526 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014526.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014526.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-014526.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014526.step3.totals.json`
  - **TC-014527** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014527 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014527.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014527.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014527.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014527.step3.totals.json`
  - **TC-014528** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014528 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014528.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014528.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014528.step2.totals.json`
  - **TC-014530** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014530 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014530.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014531** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014531 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014531.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014533** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device — TC-014533 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014533.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_5542** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014410** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014410 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014410.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014411** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014411 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014411.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014412** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014412 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014412.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014414** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014414 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014414.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014415** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014415 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014415.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014416** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014416 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014416.json` — 3 segments, 30 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014417** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014417 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014417.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014418** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014418 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014418.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014420** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014420 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014420.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014421** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014421 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014421.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014428** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014428 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014428.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014429** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014429 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014429.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014430** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014430 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014430.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014431** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014431 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014431.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014432** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014432 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014432.json` — 3 segments, 30 elements (12 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014433** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014433 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014433.json` — 3 segments, 27 elements (9 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014434** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014434 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014434.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014435** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014435 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014435.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014435.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-014435.step2.reversal.json`
  - **TC-014436** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014436 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014436.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014436.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014436.step2.timeout-reversal.json`
  - **TC-014437** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014437 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014437.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014437.step1.purchase.json`
    - Step 2 (void, Purchase Reversal): `test_data/TD-TC-014437.step2.void.json`
  - **TC-014438** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014438 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014438.step1.purchase.json` — 3 segments, 54 elements (19 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014438.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014438.step2.timeout-reversal.json`
  - **TC-014439** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014439 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014439.step1.purchase.json` — 3 segments, 53 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014439.step1.purchase.json`
    - Step 2 (split_tender, Purchase/Capture): `test_data/TD-TC-014439.step2.split-tender.json`
  - **TC-014440** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014440 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014440.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014440.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014440.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014440.step3.timeout-reversal.json`
  - **TC-014441** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014441 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014441.step1.purchase.json` — 3 segments, 81 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014441.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014441.step2.timeout-reversal.json`
    - Step 3 (purchase, Purchase/Capture): `test_data/TD-TC-014441.step3.purchase.json`
  - **TC-014442** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014442 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014442.step1.purchase.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014442.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014442.step2.timeout-reversal.json`
  - **TC-014443** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014443 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014443.step1.purchase.json` — 3 segments, 108 elements (36 provisional, 12 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014443.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014443.step2.timeout-reversal.json`
    - Step 3 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014443.step3.timeout-reversal.json`
    - Step 4 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014443.step4.timeout-reversal.json`
  - **TC-014444** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014444 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014444.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014444.step1.purchase.json`
    - Step 2 (reversal, Purchase Reversal): `test_data/TD-TC-014444.step2.reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014444.step3.totals.json`
  - **TC-014445** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014445 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014445.step1.purchase.json` — 4 segments, 68 elements (23 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014445.step1.purchase.json`
    - Step 2 (timeout_reversal, Time-out Reversal): `test_data/TD-TC-014445.step2.timeout-reversal.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014445.step3.totals.json`
  - **TC-014446** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014446 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014446.step1.purchase.json` — 4 segments, 44 elements (14 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (purchase, Purchase/Capture): `test_data/TD-TC-014446.step1.purchase.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014446.step2.totals.json`
  - **TC-014449** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014449 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014449.json` — 3 segments, 30 elements (12 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014451** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014451 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014451.json` — 3 segments, 30 elements (13 provisional, 5 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 0011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014452** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014452 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014452.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 6011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014453** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014453 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014453.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = B011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014454** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe — TC-014454 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014454.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = A011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@HOSPITALITY-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@MCC_5542** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-PURCHASE-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Purchase/Capture – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014595** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-014595 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014595.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014596** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-014596 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014596.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014597** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-014597 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014597.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014598** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-014598 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014598.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014598.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-014598.step2.void-return.json`
  - **TC-014599** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-014599 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014599.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014599.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-014599.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014599.step3.totals.json`
  - **TC-014600** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-014600 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014600.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014600.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014600.step2.totals.json`
  - **TC-014601** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Magnetic Stripe — TC-014601 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014601.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MOBILE** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014602** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014602 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014602.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014603** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014603 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014603.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014604** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014604 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014604.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014605** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014605 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014605.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014605.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-014605.step2.void-return.json`
  - **TC-014606** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014606 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014606.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014606.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-014606.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014606.step3.totals.json`
  - **TC-014607** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014607 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014607.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014607.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014607.step2.totals.json`
  - **TC-014608** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Mobile Commerce Device — TC-014608 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014608.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MOBILE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MOBILE@MCC_6051** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MOBILE@MCC_6211** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MOBILE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MOBILE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-CONTACTLESS_MOBILE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Contactless Mobile Commerce Device (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
  - **TC-014588** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Magnetic Stripe — TC-014588 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014588.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7011` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014589** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Magnetic Stripe — TC-014589 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014589.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7012` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014590** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Magnetic Stripe — TC-014590 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014590.json` — 3 segments, 27 elements (10 provisional, 3 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.PromptCode = 7013` (spec_derived, pNone); `100.SegmentLength = 165` (spec_derived, pNone)
  - **TC-014591** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Magnetic Stripe — TC-014591 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014591.step1.return.json` — 3 segments, 54 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014591.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-014591.step2.void-return.json`
  - **TC-014592** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Magnetic Stripe — TC-014592 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014592.step1.return.json` — 4 segments, 71 elements (27 provisional, 9 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014592.step1.return.json`
    - Step 2 (void_return, Void of a Merchandise Return): `test_data/TD-TC-014592.step2.void-return.json`
    - Step 3 (totals, TOTALS): `test_data/TD-TC-014592.step3.totals.json`
  - **TC-014593** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Magnetic Stripe — TC-014593 · `None` · verification `PASS` · review `pending_sme`
    - Test data: `test_data/TD-TC-014593.step1.return.json` — 4 segments, 44 elements (18 provisional, 6 awaiting client value)
    - Key values: `100.InformationByte = 0` (qe_sample_observed, pNone); `100.NonfuelAmount = 1500` (spec_derived, pNone); `100.PartialApprovalIndicator = 1` (qe_sample_observed, pNone); `100.SegmentLength = 165` (spec_derived, pNone); `100.SegmentType = 100` (spec_derived, pNone)
    - Step 1 (return, Merchandise Return): `test_data/TD-TC-014593.step1.return.json`
    - Step 2 (totals, TOTALS): `test_data/TD-TC-014593.step2.totals.json`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@MAIL_ORDER-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@MCC_6051** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@MCC_6211** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@PETROLEUM-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@SUPERMARKET-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`
- **TS-ATL105-DEBIT-BANK_OF_AMERICA_DIRECT-RETURN-MAGSTRIPE@UTILITIES-ATTENDED** — BUYPASS ATL105 Bank of America Direct Debit Merchandise Return – Magnetic Stripe (`business_scenario`), chain `request`, expects response `None`, review `dev_approved`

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
